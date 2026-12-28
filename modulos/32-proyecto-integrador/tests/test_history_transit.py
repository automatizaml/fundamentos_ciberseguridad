"""Unit contracts with genuine RSA-OAEP/AES-KWP/AES-GCM; HTTP/KMS native separate."""
import copy
import secrets
import unittest

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.keywrap import aes_key_unwrap_with_padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from app.archive_tiers import ArchiveError
from app.history_keys import Schedule, encrypt_history, decrypt_history, generation
from app.history_kms import Broker
from app.history_transit import (TransitBackend, import_schedule, name_for, ciphertext,
                                parse_cipher, b64, decode, validate_manifest, json_response)


class FakeTransit:
    """Controlled API double, no network claim; independently unwrap and exercise crypto."""
    def __init__(self):
        self.rsa = rsa.generate_private_key(public_exponent=65537, key_size=4096)
        self.keys = {}
        self.drift = {}
        self.off = False
        self.calls = []

    def request(self, method, op, name=None, payload=None, missing=False):
        self.calls.append((method, op, name))
        if self.off:
            raise ArchiveError("TEST_OFFLINE")
        if op == "wrapping_key":
            return {"public_key": self.rsa.public_key().public_bytes(serialization.Encoding.PEM,
                                                                      serialization.PublicFormat.SubjectPublicKeyInfo).decode()}
        if op == "keys":
            if name not in self.keys:
                if missing:
                    return None
                raise ArchiveError("MISSING")
            return dict(name=name, type="aes256-gcm96", exportable=False, allow_plaintext_backup=False,
                        deletion_allowed=False, derived=False, imported_key=True, supports_encryption=True,
                        supports_decryption=True, min_decryption_version=1, min_encryption_version=0,
                        keys={"1":1}, **self.drift)
        if op == "import":
            assert name not in self.keys and payload["allow_rotation"] is False
            wrapped = decode(payload["ciphertext"])
            ephemeral = self.rsa.decrypt(wrapped[:512], padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),
                                                                       algorithm=hashes.SHA256(), label=None))
            self.keys[name] = aes_key_unwrap_with_padding(ephemeral, wrapped[512:])
            return {}
        associated = decode(payload["associated_data"])
        aes = AESGCM(self.keys[name])
        if op == "encrypt":
            assert payload["key_version"] == 1
            nonce = secrets.token_bytes(12)
            return {"ciphertext": ciphertext(nonce + aes.encrypt(nonce, decode(payload["plaintext"]), associated))}
        if op == "decrypt":
            raw = parse_cipher(payload["ciphertext"])
            return {"plaintext": b64(aes.decrypt(raw[:12], raw[12:], associated))}
        raise AssertionError(op)


class TransitCore(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schedule = Schedule(tuple(secrets.token_hex(32) for _ in range(2)))

    def setUp(self):
        self.api = FakeTransit()
        self.manifest = import_schedule(self.api, self.schedule)
        self.backend = TransitBackend(self.api, self.manifest)
        self.purpose = "lab32/history/v1/lab-a/" + "1"*64

    def test_byok_and_both_cipher_formats(self):
        for i, key in enumerate(self.schedule.values):
            self.assertEqual(self.api.keys[name_for(self.schedule.anchor,i)], bytes.fromhex(key))
        legacy = encrypt_history(self.schedule.values[0], self.purpose, b"legacy")
        current = encrypt_history(self.schedule, self.purpose, b"current")
        self.assertEqual(self.backend.decrypt(self.purpose, legacy), b"legacy")
        self.assertEqual(self.backend.decrypt(self.purpose, current), b"current")
        new = self.backend.encrypt(self.purpose, b"new")
        self.assertEqual(generation(new), 1)
        self.assertEqual(decrypt_history(self.schedule, self.purpose, new), b"new")

    def test_wrong_purpose_and_cipher_version(self):
        blob = self.backend.encrypt(self.purpose, b"test")
        for purpose in ("not-history", self.purpose.replace("lab-a","lab-b"), self.purpose[:-1]+"2"):
            with self.assertRaises(Exception):
                self.backend.decrypt(purpose, blob)
        with self.assertRaises(ArchiveError):
            parse_cipher("vault:v2:" + b64(b"x"*60))

    def test_wrong_key_proof_rejected(self):
        name = name_for(self.schedule.anchor, 0)
        self.api.keys[name] = secrets.token_bytes(32)
        with self.assertRaises(Exception):
            TransitBackend(self.api,self.manifest)

    def test_manifest_tampering_and_reimport(self):
        for field,value in (("anchor","0"*64),("generation",2),("fingerprints",["a"*64,"b"*64])):
            m = copy.deepcopy(self.manifest);m[field]=value
            with self.assertRaises(ArchiveError):validate_manifest(m)
        with self.assertRaises(ArchiveError):
            import_schedule(self.api,self.schedule)

    def test_external_broker_no_fallback_and_acl(self):
        broker = Broker(self.backend,frozenset({1020}),frozenset({1021}))
        pin = dict(generation=1,anchor=self.schedule.anchor)
        descr = broker.process(1020,dict(op="describe",**pin))
        self.assertEqual(descr["anchor"],self.schedule.anchor)
        with self.assertRaises(ArchiveError):
            broker.process(1020,dict(op="encrypt",**pin,purpose=self.purpose,data=b64(b"data")))
        blob = decode(broker.process(1021,dict(op="encrypt",**pin,purpose=self.purpose,data=b64(b"data"))))
        self.assertEqual(decode(broker.process(1020,dict(op="decrypt",**pin,purpose=self.purpose,data=b64(blob)))),b"data")
        self.api.off = True
        for uid,req in ((1020,dict(op="describe",**pin)),(1021,dict(op="encrypt",**pin,purpose=self.purpose,data=b64(b"data"))),
                        (1020,dict(op="decrypt",**pin,purpose=self.purpose,data=b64(blob)))):
            with self.assertRaises(ArchiveError):broker.process(uid,req)

    def test_metadata_drift_rejected(self):
        self.api.drift = {"latest_version":2}
        with self.assertRaises(ArchiveError):self.backend.verify_active()

    def test_strict_json_and_base64(self):
        with self.assertRaises(ArchiveError):json_response(b'{"data":{},"data":{}}')
        with self.assertRaises(ArchiveError):decode("a===")
        with self.assertRaises(ArchiveError):parse_cipher("vault:v01:"+b64(b"x"*60))


if __name__ == "__main__":
    unittest.main()
