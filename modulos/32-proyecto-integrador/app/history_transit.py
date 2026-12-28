"""Proveedor OpenBao Transit de laboratorio: BYOK verificado, AES-GCM interoperable.
No modifica objetos históricos ni exporta claves del KMS. Sólo TLS loopback de VM aislada.
"""
import argparse
import base64
import hmac
import json
import os
from pathlib import Path
import re
import secrets
import ssl

import httpx
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.keywrap import aes_key_wrap_with_padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from .archive_tiers import ArchiveError, MAX_BLOB, hexstr, integer, read_at, require, strict_json, write_at
from .crypto import canonical, sha
from .log_reader import private_dir

URL = "https://127.0.0.1:18200"
MAX_RESPONSE = 2 * MAX_BLOB + 8192
MAX_MANIFEST = 65536
MAX_GENERATIONS = 16
CIPHER_PREFIX = "vault:v1:"
MANIFEST = "transit-manifest.json"
PIN = "transit-pin.json"
PURPOSE = re.compile(r"lab32/history/v1/(lab-a|lab-b)/[0-9a-f]{64}")
NAME = re.compile(r"lab32-[a-f0-9]{64}-g[0-9]{2}")


def b64(raw):
    require(isinstance(raw, bytes) and 1 <= len(raw) <= MAX_BLOB, "TRANSIT_BYTES")
    return base64.b64encode(raw).decode("ascii")


def decode(value):
    require(isinstance(value, str) and 4 <= len(value) <= 2 * MAX_BLOB, "TRANSIT_BYTES")
    try:
        raw = base64.b64decode(value, validate=True)
    except (ValueError, TypeError):
        raise ArchiveError("TRANSIT_BYTES") from None
    require(b64(raw) == value, "TRANSIT_BASE64")
    return raw


def ciphertext(raw):
    require(isinstance(raw, bytes) and 29 <= len(raw) <= MAX_BLOB, "TRANSIT_CIPHER")
    return CIPHER_PREFIX + b64(raw)


def parse_cipher(value):
    require(isinstance(value, str) and value.startswith(CIPHER_PREFIX), "TRANSIT_VERSION")
    raw = decode(value[len(CIPHER_PREFIX):])
    require(29 <= len(raw) <= MAX_BLOB, "TRANSIT_CIPHER")
    return raw


def json_response(raw):
    # OpenBao replies are JSON but not necessarily in canonical order.
    def pairs(items):
        obj = {}
        for k, v in items:
            require(k not in obj, "TRANSIT_DUPLICATE_JSON")
            obj[k] = v
        return obj
    result = json.loads(raw, object_pairs_hook=pairs)
    require(isinstance(result, dict), "TRANSIT_REPLY")
    return result


class TransitHTTP:
    """Pinned CA, fixed endpoint, no proxy/redirect or environment credentials."""
    def __init__(self, ca, token):
        require(isinstance(ca, bytes) and 1 <= len(ca) <= 32768 and isinstance(token, str)
                and re.fullmatch(r"[A-Za-z0-9._-]{8,2048}", token), "TRANSIT_CREDENTIAL")
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        context.minimum_version = ssl.TLSVersion.TLSv1_2
        context.load_verify_locations(cadata=ca.decode("ascii"))
        self.client = httpx.Client(verify=context, base_url=URL, trust_env=False,
                                   follow_redirects=False, timeout=httpx.Timeout(1.2),
                                   headers={"X-Vault-Token": token})

    @classmethod
    def from_dir(cls, root, filename):
        require(filename in ("admin.token", "runtime.token"), "TRANSIT_CREDENTIAL_FILE")
        with private_dir(root) as fd:
            ca = read_at(fd, "ca.pem", 32768)
            token = read_at(fd, filename, 2048).decode("ascii")
        return cls(ca, token)

    def close(self):
        self.client.close()

    def request(self, method, op, name=None, payload=None, missing=False):
        # Paths generated internally; never support arbitrary API paths.
        require(op in ("wrapping_key", "keys", "import", "encrypt", "decrypt"), "TRANSIT_OPERATION")
        if op == "wrapping_key":
            require(name is None and method == "GET", "TRANSIT_PATH")
            path = "/v1/transit/wrapping_key"
        else:
            require(isinstance(name, str) and NAME.fullmatch(name), "TRANSIT_NAME")
            path = "/v1/transit/" + ("keys/" + name + "/import" if op == "import" else op + "/" + name)
            require(method == ("GET" if op == "keys" else "POST"), "TRANSIT_METHOD")
        try:
            with self.client.stream(method, path, json=payload) as response:
                if missing and op == "keys" and response.status_code == 404:
                    return None
                require(response.status_code in (200, 204), "TRANSIT_HTTP_" + op.upper() + "_" + str(response.status_code))
                raw = bytearray()
                for chunk in response.iter_bytes():
                    require(len(raw) + len(chunk) <= MAX_RESPONSE, "TRANSIT_RESPONSE_BOUND")
                    raw.extend(chunk)
                if op == "import" and response.status_code == 204 and not raw:
                    return {}
                body = json_response(bytes(raw))
                if op == "import" and body.get("data") is None:
                    return {}
                require(isinstance(body.get("data"), dict), "TRANSIT_RESPONSE")
                return body["data"]
        except ArchiveError:
            raise
        except Exception:
            raise ArchiveError("TRANSIT_UNAVAILABLE_" + op.upper()) from None


def name_for(anchor, gen):
    require(hexstr(anchor, 64) and integer(gen, 0, MAX_GENERATIONS), "TRANSIT_PIN")
    return f"lab32-{anchor}-g{gen:02d}"


def commitment(fps):
    return sha(canonical(["lab32/history/key-schedule/v1", list(fps)]))


def aad(gen, purpose):
    require(integer(gen, 0, MAX_GENERATIONS) and isinstance(purpose, str) and PURPOSE.fullmatch(purpose),
            "TRANSIT_PURPOSE")
    return (purpose.encode("ascii") if gen == 0 else
            canonical(["lab32/history/seal/v2", purpose, gen.to_bytes(4, "big").hex()]))


def proof_aad(anchor, gen):
    return canonical(["lab32/transit/import-proof/v1", anchor, gen])


def metadata_checked(data, name):
    require(isinstance(data, dict) and data.get("name") == name and data.get("type") == "aes256-gcm96"
            and data.get("exportable") is False and data.get("allow_plaintext_backup") is False
            and data.get("deletion_allowed") is False and data.get("derived") is False
            and data.get("imported_key") is True
            and data.get("supports_encryption") is True and data.get("supports_decryption") is True
            and type(data.get("min_decryption_version")) is int and data["min_decryption_version"] == 1
            and type(data.get("min_encryption_version")) is int and data["min_encryption_version"] in (0, 1)
            and isinstance(data.get("keys"), dict) and set(data["keys"]) == {"1"}
            and data.get("latest_version", 1) == 1
            and data.get("convergent_encryption", False) is False
            and data.get("auto_rotate_period", 0) in (0, "0s"), "TRANSIT_KEY_POLICY")


def wrap_key(public_pem, key):
    require(isinstance(public_pem, str) and len(public_pem) <= 4096 and isinstance(key, bytes)
            and len(key) == 32, "TRANSIT_IMPORT_INPUT")
    pub = serialization.load_pem_public_key(public_pem.encode("ascii"))
    require(isinstance(pub, rsa.RSAPublicKey) and pub.key_size == 4096, "TRANSIT_WRAP_RSA")
    ephemeral = secrets.token_bytes(32)
    wrapped = pub.encrypt(ephemeral, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),
                                                 algorithm=hashes.SHA256(), label=None))
    return b64(wrapped + aes_key_wrap_with_padding(ephemeral, key))


def validate_manifest(value):
    require(isinstance(value, dict) and set(value) == {"version", "generation", "anchor", "fingerprints", "proofs"}
            and type(value["version"]) is int and value["version"] == 1
            and integer(value["generation"], 1, MAX_GENERATIONS) and hexstr(value["anchor"], 64),
            "TRANSIT_MANIFEST")
    fps, proofs = value["fingerprints"], value["proofs"]
    n = value["generation"] + 1
    require(isinstance(fps, list) and len(fps) == n and all(hexstr(x, 64) for x in fps)
            and len(set(fps)) == n and hmac.compare_digest(commitment(fps), value["anchor"])
            and isinstance(proofs, list) and len(proofs) == n, "TRANSIT_MANIFEST_PIN")
    for i, proof in enumerate(proofs):
        require(isinstance(proof, dict) and set(proof) == {"name", "ciphertext", "digest"}
                and proof["name"] == name_for(value["anchor"], i) and hexstr(proof["digest"], 64)
                and len(parse_cipher(proof["ciphertext"])) == 60, "TRANSIT_PROOF")
    return value


class TransitBackend:
    """No raw AES material. Bound to a trusted import manifest; no local fallback."""
    def __init__(self, client, manifest):
        m = validate_manifest(manifest)
        self.client = client
        self.generation = m["generation"]
        self.anchor = m["anchor"]
        self.fingerprints = tuple(m["fingerprints"])
        self.proofs = tuple((p["name"], p["ciphertext"], p["digest"]) for p in m["proofs"])
        for i in range(self.generation + 1):
            self.verify(i)

    def verify(self, gen):
        require(integer(gen, 0, self.generation), "TRANSIT_GENERATION")
        name, witness, digest = self.proofs[gen]
        metadata_checked(self.client.request("GET", "keys", name), name)
        result = self.client.request("POST", "decrypt", name,
                                     {"ciphertext": witness, "associated_data": b64(proof_aad(self.anchor, gen))})
        plain = decode(result.get("plaintext"))
        require(len(plain) == 32 and hmac.compare_digest(sha(plain), digest), "TRANSIT_PROOF_MISMATCH")

    def verify_active(self):
        self.verify(self.generation)

    def encrypt(self, purpose, data):
        gen = self.generation
        associated = aad(gen, purpose)
        self.verify(gen)
        result = self.client.request("POST", "encrypt", self.proofs[gen][0],
                  {"plaintext": b64(data), "associated_data": b64(associated), "key_version": 1})
        raw = parse_cipher(result.get("ciphertext"))
        require(len(raw) == len(data) + 28, "TRANSIT_ENCRYPT_LENGTH")
        return b"LAB32V2" + gen.to_bytes(4, "big") + raw

    def decrypt(self, purpose, blob):
        from .history_keys import generation
        gen = generation(blob)
        associated = aad(gen, purpose)
        self.verify(gen)
        raw = blob[7:] if gen == 0 else blob[11:]
        result = self.client.request("POST", "decrypt", self.proofs[gen][0],
                    {"ciphertext": ciphertext(raw), "associated_data": b64(associated)})
        plain = decode(result.get("plaintext"))
        require(len(plain) == len(raw) - 28, "TRANSIT_DECRYPT_LENGTH")
        return plain

    def close(self):
        self.client.close()


def import_schedule(client, schedule):
    """Operator only; all names must be new. A partial import is HOLD, never auto-delete."""
    from .history_keys import Schedule
    require(isinstance(schedule, Schedule), "TRANSIT_ROTATED_SCHEDULE_REQUIRED")
    an = schedule.anchor
    names = [name_for(an, i) for i in range(schedule.generation + 1)]
    require(all(client.request("GET", "keys", name, missing=True) is None for name in names),
            "TRANSIT_IMPORT_EXISTS")
    pem = client.request("GET", "wrapping_key").get("public_key")
    proofs = []
    for i, (name, v) in enumerate(zip(names, schedule.values)):
        key = bytes.fromhex(v)
        wrapped = wrap_key(pem, key)
        client.request("POST", "import", name, {"ciphertext": wrapped, "hash_function": "SHA256",
                       "type": "aes256-gcm96", "allow_rotation": False, "exportable": False,
                       "allow_plaintext_backup": False, "derived": False, "convergent_encryption": False})
        secret = secrets.token_bytes(32)
        nonce = secrets.token_bytes(12)
        witness = ciphertext(nonce + AESGCM(key).encrypt(nonce, secret, proof_aad(an, i)))
        proofs.append({"name": name, "ciphertext": witness, "digest": sha(secret)})
    manifest = {"version": 1, "generation": schedule.generation, "anchor": an,
                "fingerprints": [sha(bytes.fromhex(v)) for v in schedule.values], "proofs": proofs}
    # Prove imported keys, plus reverse interoperability from OpenBao to AES-GCM.
    backend = TransitBackend(client, manifest)
    for i, name in enumerate(names):
        plain = secrets.token_bytes(32)
        auth = proof_aad(an, i)
        result = client.request("POST", "encrypt", name,
                                {"plaintext": b64(plain), "associated_data": b64(auth), "key_version": 1})
        raw = parse_cipher(result.get("ciphertext"))
        require(len(raw) == 60 and AESGCM(bytes.fromhex(schedule.values[i])).decrypt(raw[:12], raw[12:], auth) == plain,
                "TRANSIT_INTEROP")
    return manifest


def load_backend(root):
    with private_dir(root) as fd:
        names = os.listdir(fd)
        require(not any(n == "history.key" or n.startswith("history.keys.") or n == "admin.token" for n in names),
                "TRANSIT_MIXED_CUSTODY")
        pin = strict_json(read_at(fd, PIN, 1024))
        require(isinstance(pin, dict) and set(pin) == {"version", "manifest_sha256"}
                and type(pin["version"]) is int and pin["version"] == 1
                and hexstr(pin["manifest_sha256"], 64), "TRANSIT_CONFIG_PIN")
        raw = read_at(fd, MANIFEST, MAX_MANIFEST)
        require(hmac.compare_digest(sha(raw), pin["manifest_sha256"]), "TRANSIT_MANIFEST_HASH")
        manifest = strict_json(raw)
    client = TransitHTTP.from_dir(root, "runtime.token")
    try:
        return TransitBackend(client, manifest)
    except BaseException:
        client.close()
        raise


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--authorized-disposable-linux-vm", action="store_true")
    p.add_argument("--offline-api-and-workers-stopped", action="store_true")
    p.add_argument("--keys-dir", type=Path, required=True)
    p.add_argument("--admin-dir", type=Path, required=True)
    p.add_argument("--manifest-dir", type=Path, required=True)
    a = p.parse_args()
    if os.getuid() == 0 or not a.authorized_disposable_linux_vm or not a.offline_api_and_workers_stopped:
        p.error("VM de laboratorio descartable, no root, procesos detenidos")
    try:
        from .history_keys import read_key
        require(len({x.resolve() for x in (a.keys_dir, a.admin_dir, a.manifest_dir)}) == 3,
                "TRANSIT_SEPARATE_DIRS")
        with private_dir(a.manifest_dir) as fd:
            require(MANIFEST not in os.listdir(fd), "TRANSIT_MANIFEST_EXISTS")
            client = TransitHTTP.from_dir(a.admin_dir, "admin.token")
            try:
                raw = canonical(import_schedule(client, read_key(a.keys_dir)))
            finally:
                client.close()
            write_at(fd, MANIFEST, raw)
            os.fsync(fd)
        print("TRANSIT_IMPORT_VERIFIED manifest_sha256=" + sha(raw))
        return 0
    except Exception as error:
        code = str(error) if isinstance(error, ArchiveError) and re.fullmatch(r"[A-Z0-9_]{3,64}", str(error)) else "TRANSIT_IMPORT_FAILURE"
        print("HOLD_TRANSIT_IMPORT:", code, "revisar importación parcial y custodia; no borrar ni reintentar ciegamente")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
