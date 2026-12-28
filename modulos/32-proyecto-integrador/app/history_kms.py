"""Broker criptográfico Unix opt-in de LAB32, software fixture; no HSM ni KMS comercial.

La clave de archivo permanece en el proceso custodio. La API es exclusivamente
describe/encrypt/decrypt para propósitos históricos sintéticos. No exporta ni rota.
"""
from dataclasses import dataclass, field
import argparse
import base64
import binascii
import hmac
import os
from pathlib import Path
import re
import signal
import socket
import stat
import struct
import time

from .archive_tiers import (ArchiveError, MAX_BLOB, hexstr, integer, read_at,
                            require, strict_json, write_at)
from .crypto import canonical, sha
from .log_reader import private_dir

SOCKET = "history-kms.sock"
CONFIG = "history.kms.json"
MAX_GENERATION = 16
MAX_FRAME = 4 * ((MAX_BLOB + 2) // 3) + 4096
DEADLINE = 3.0
PURPOSE = re.compile(r"lab32/history/v1/(lab-a|lab-b)/[0-9a-f]{64}")
MAX_UID = 2**32 - 2


def peer_uid(sock):
    if not hasattr(socket, "SO_PEERCRED"):
        raise ArchiveError("KMS_LINUX_ONLY")
    _, uid, _ = struct.unpack("3I", sock.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, 12))
    return uid


def remain(sock, deadline):
    left = deadline - time.monotonic()
    require(left > 0, "KMS_TIMEOUT")
    sock.settimeout(left)


def recv_exact(sock, n, deadline):
    out = bytearray()
    while len(out) < n:
        remain(sock, deadline)
        part = sock.recv(min(65536, n - len(out)))
        require(bool(part), "KMS_TRUNCATED")
        out.extend(part)
    return bytes(out)


def recv_frame(sock, deadline):
    n = int.from_bytes(recv_exact(sock, 4, deadline), "big")
    require(1 <= n <= MAX_FRAME, "KMS_FRAME")
    return strict_json(recv_exact(sock, n, deadline))


def send_frame(sock, record, deadline):
    raw = canonical(record)
    require(1 <= len(raw) <= MAX_FRAME, "KMS_FRAME")
    remain(sock, deadline)
    sock.sendall(len(raw).to_bytes(4, "big") + raw)


def b64(raw):
    require(isinstance(raw, bytes) and 1 <= len(raw) <= MAX_BLOB, "KMS_DATA")
    return base64.b64encode(raw).decode("ascii")


def decode(value):
    require(isinstance(value, str) and 4 <= len(value) <= MAX_FRAME, "KMS_DATA")
    try:
        raw = base64.b64decode(value, validate=True)
    except (ValueError, binascii.Error):
        raise ArchiveError("KMS_DATA") from None
    require(1 <= len(raw) <= MAX_BLOB and b64(raw) == value, "KMS_DATA")
    return raw


def fingerprints_commitment(fps):
    return sha(canonical(["lab32/history/key-schedule/v1", list(fps)]))


def endpoint(socket_dir, expected_uid, *, require_socket=True):
    path = Path(socket_dir)
    require(path.is_absolute() and path.resolve(strict=True) == path and
            len(os.fsencode(path / SOCKET)) <= 107, "KMS_SOCKET_PATH")
    st = path.lstat()
    # El grupo puede atravesar, pero no reemplazar el socket ni escribir en el directorio.
    require(stat.S_ISDIR(st.st_mode) and st.st_uid == expected_uid and
            not st.st_mode & 0o027, "KMS_SOCKET_DIRECTORY")
    sock = path / SOCKET
    if require_socket:
        st = sock.lstat()
        require(stat.S_ISSOCK(st.st_mode) and st.st_uid == expected_uid and
                not st.st_mode & 0o117 and st.st_nlink == 1, "KMS_SOCKET_FILE")
    return sock


def exchange(socket_dir, uid, request):
    deadline = time.monotonic() + DEADLINE
    try:
        path = endpoint(socket_dir, uid)
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as sock:
            remain(sock, deadline)
            sock.connect(str(path))
            # Autenticar al custodio antes de enviar un plaintext.
            require(peer_uid(sock) == uid, "KMS_PEER")
            send_frame(sock, request, deadline)
            reply = recv_frame(sock, deadline)
        require(isinstance(reply, dict) and set(reply) == {"ok", "result"}
                and reply["ok"] is True, "KMS_REJECTED")
        return reply["result"]
    except Exception:
        raise ArchiveError("KMS_UNAVAILABLE_OR_REJECTED") from None


@dataclass(frozen=True)
class RemoteSchedule:
    """Proxy con generation/anchor anclados en SQL; no tiene material de claves."""
    socket_dir: Path = field(repr=False)
    uid: int
    generation: int
    anchor: str
    fingerprints: tuple[str, ...] = field(repr=False)

    def __post_init__(self):
        require(integer(self.uid, 1, MAX_UID) and integer(self.generation, 1, MAX_GENERATION)
                and hexstr(self.anchor, 64) and len(self.fingerprints) == self.generation + 1
                and all(hexstr(f, 64) for f in self.fingerprints)
                and len(set(self.fingerprints)) == len(self.fingerprints)
                and hmac.compare_digest(fingerprints_commitment(self.fingerprints), self.anchor),
                "KMS_METADATA")

    @staticmethod
    def from_config(value):
        require(isinstance(value, dict) and set(value) ==
                {"version", "socket_dir", "server_uid", "generation", "anchor"}
                and type(value["version"]) is int and value["version"] == 1
                and isinstance(value["socket_dir"], str)
                and integer(value["server_uid"], 1, MAX_UID)
                and integer(value["generation"], 1, MAX_GENERATION)
                and hexstr(value["anchor"], 64), "KMS_CONFIG")
        path = Path(value["socket_dir"])
        pin = {"generation": value["generation"], "anchor": value["anchor"]}
        result = exchange(path, value["server_uid"], {"op": "describe", **pin})
        require(isinstance(result, dict) and set(result) == {"generation", "anchor", "fingerprints"}
                and type(result["generation"]) is int and result["generation"] == pin["generation"] and result["anchor"] == pin["anchor"]
                and isinstance(result["fingerprints"], list), "KMS_METADATA")
        return RemoteSchedule(path, value["server_uid"], pin["generation"], pin["anchor"],
                              tuple(result["fingerprints"]))

    def ask(self, operation, **args):
        return exchange(self.socket_dir, self.uid, {"op": operation, "generation": self.generation,
                                                   "anchor": self.anchor, **args})

    def live(self):
        try:
            r = self.ask("describe")
            return r == {"generation": self.generation, "anchor": self.anchor,
                         "fingerprints": list(self.fingerprints)}
        except (ValueError, OSError):
            return False

    def encrypt(self, purpose, data):
        require(isinstance(purpose, str) and PURPOSE.fullmatch(purpose), "KMS_PURPOSE")
        result = decode(self.ask("encrypt", purpose=purpose, data=b64(data)))
        from .history_keys import generation
        require(generation(result) == self.generation and len(result) == len(data) + 39, "KMS_ENCRYPT_RESULT")
        return result

    def decrypt(self, purpose, blob):
        require(isinstance(purpose, str) and PURPOSE.fullmatch(purpose), "KMS_PURPOSE")
        from .history_keys import generation
        gen = generation(blob)
        require(gen <= self.generation, "KMS_GENERATION")
        result = decode(self.ask("decrypt", purpose=purpose, data=b64(blob)))
        require(len(result) == len(blob) - (35 if gen == 0 else 39), "KMS_DECRYPT_RESULT")
        return result


class Broker:
    def __init__(self, schedule, readers, writers):
        from .history_keys import Schedule
        from .history_transit import TransitBackend
        require(isinstance(schedule, (Schedule, TransitBackend)) and isinstance(readers, frozenset)
                and isinstance(writers, frozenset) and bool(readers | writers)
                and all(integer(uid, 1, MAX_UID) for uid in readers | writers), "KMS_POLICY")
        self.schedule = schedule
        self.readers = readers
        self.writers = writers
        self.external = isinstance(schedule, TransitBackend)
        self.fps = schedule.fingerprints if self.external else tuple(sha(bytes.fromhex(v)) for v in schedule.values)

    def process(self, uid, request):
        # Ningún UID no autorizado recibe siquiera metadata.
        require(uid in self.readers | self.writers, "KMS_DENIED")
        require(isinstance(request, dict) and "op" in request and
                request.get("generation") == self.schedule.generation
                and type(request["generation"]) is int
                and isinstance(request.get("anchor"), str)
                and hmac.compare_digest(request["anchor"], self.schedule.anchor), "KMS_PIN")
        op = request["op"]
        base = {"op", "generation", "anchor"}
        if op == "describe":
            require(set(request) == base, "KMS_REQUEST")
            if self.external:self.schedule.verify_active()
            return {"generation": self.schedule.generation, "anchor": self.schedule.anchor,
                    "fingerprints": list(self.fps)}
        require(op in ("encrypt", "decrypt") and set(request) == base | {"purpose", "data"}
                and isinstance(request["purpose"], str) and PURPOSE.fullmatch(request["purpose"]),
                "KMS_REQUEST")
        require(op != "encrypt" or uid in self.writers, "KMS_DENIED")
        raw = decode(request["data"])
        from .history_keys import encrypt_history, decrypt_history
        if self.external:
            result = (self.schedule.encrypt if op == "encrypt" else self.schedule.decrypt)(request["purpose"], raw)
        else:
            result = (encrypt_history if op == "encrypt" else decrypt_history)(
                self.schedule, request["purpose"], raw)
        return b64(result)

    def handle(self, conn):
        deadline = time.monotonic() + DEADLINE
        try:
            uid = peer_uid(conn)
            require(uid in self.readers | self.writers, "KMS_DENIED")
            result = self.process(uid, recv_frame(conn, deadline))
            send_frame(conn, {"ok": True, "result": result}, deadline)
        except Exception:
            # No traceback, claves, AAD, ciphertext o plaintext en stdout/respuesta.
            try:
                send_frame(conn, {"ok": False, "result": None}, deadline)
            except Exception:
                pass

    def serve(self, socket_dir, stop, ready=lambda: None):
        path = endpoint(socket_dir, os.getuid(), require_socket=False)
        require(not os.path.lexists(path), "KMS_SOCKET_EXISTS")
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as server:
            old = os.umask(0o077)
            try:
                server.bind(str(path))
            finally:
                os.umask(old)
            own = path.lstat()
            try:
                # Directorio 0700 para fixture; 2750 + grupo dedicado para roles OS.
                os.chmod(path, 0o660)
                server.listen(8)
                server.settimeout(0.2)
                ready()
                while not stop.is_set():
                    try:
                        conn, _ = server.accept()
                    except socket.timeout:
                        continue
                    with conn:
                        self.handle(conn)
            finally:
                # No borrar un socket cambiado o ajeno.
                try:
                    st = path.lstat()
                    if (st.st_dev, st.st_ino) == (own.st_dev, own.st_ino):
                        path.unlink()
                except FileNotFoundError:
                    pass


def configure(root, socket_dir, uid):
    """Activación offline, sólo para una instancia ya rotada y sin llaves locales."""
    from .db import Database
    from .history_keys import db_state, enforce, validate
    from .crypto import validate_keyring
    with private_dir(root) as fd:
        require(not any(n == "history.key" or n.startswith("history.keys.") for n in os.listdir(fd)),
                "KMS_LOCAL_KEYS_PRESENT")
        require(CONFIG not in os.listdir(fd), "KMS_CONFIG_EXISTS")
        path = root / "lab.db"
        st = path.lstat()
        require(stat.S_ISREG(st.st_mode) and st.st_uid == os.getuid() and
                not st.st_mode & 0o077 and st.st_nlink == 1, "KMS_PRIVATE_DB")
        db = Database(sqlite_path=path)
        with db.tx() as c:
            require(c.one("SELECT status FROM system_state WHERE id=1")["status"] == "LAB_READY",
                    "KMS_NOT_READY")
            pin = db_state(c)
            require(pin is not None, "KMS_ROTATION_REQUIRED")
            config = {"version": 1, "socket_dir": str(socket_dir), "server_uid": uid, **pin}
            proxy = RemoteSchedule.from_config(config)
            keys=validate_keyring(strict_json(read_at(fd,"keys.json",32768)))
            validate(keys["audit"],proxy,[*keys["data"].values(),keys["backup"],keys["ledger"],keys["limiter"]])
            enforce(c, proxy)
        write_at(fd, CONFIG, canonical(config))
        os.fsync(fd)
    return proxy


def main():
    import threading
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--authorized-disposable-linux-vm", action="store_true")
    sub = p.add_subparsers(dest="action", required=True)
    srv = sub.add_parser("serve")
    provider = srv.add_mutually_exclusive_group(required=True)
    provider.add_argument("--keys-dir", type=Path)
    provider.add_argument("--transit-dir", type=Path)
    srv.add_argument("--socket-dir", type=Path, required=True)
    srv.add_argument("--reader-uid", type=int, action="append", default=[])
    srv.add_argument("--writer-uid", type=int, action="append", default=[])
    cfg = sub.add_parser("configure")
    cfg.add_argument("--dir", type=Path, required=True)
    cfg.add_argument("--socket-dir", type=Path, required=True)
    cfg.add_argument("--server-uid", type=int, required=True)
    cfg.add_argument("--offline-api-and-workers-stopped", action="store_true")
    a = p.parse_args()
    if os.getuid() == 0 or not a.authorized_disposable_linux_vm:
        p.error("VM propia descartable, no root")
    try:
        if a.action == "serve":
            from .history_keys import read_key
            from .history_transit import load_backend
            source = a.transit_dir or a.keys_dir
            require(source.resolve() != a.socket_dir.resolve(), "KMS_SEPARATE_DIR")
            schedule = load_backend(source) if a.transit_dir else read_key(source)
            broker = Broker(schedule, frozenset(a.reader_uid), frozenset(a.writer_uid))
            stop = threading.Event()
            for sig in (signal.SIGINT, signal.SIGTERM):
                signal.signal(sig, lambda *_: stop.set())
            try:
                broker.serve(a.socket_dir, stop, lambda: print("KMS_READY", flush=True))
            finally:
                if broker.external:schedule.close()
        else:
            require(a.offline_api_and_workers_stopped, "KMS_OFFLINE_REQUIRED")
            configure(a.dir, a.socket_dir, a.server_uid)
            print("KMS_CONFIGURED_RESTART_REQUIRED")
        return 0
    except Exception as error:
        # Diagnóstico fijo: sólo códigos internos con alfabeto acotado o errno,
        # jamás rutas, material, argumentos del usuario o tracebacks.
        code="KMS_FAILURE"
        if isinstance(error,ArchiveError) and re.fullmatch(r"[A-Z_]{3,64}",str(error)):
            code=str(error)
        elif isinstance(error,OSError) and type(error.errno) is int:
            code="OS_ERRNO_"+str(error.errno)
        print("HOLD_KMS:",code,"revisar identidad, alcance, ancla y disponibilidad; no borrar claves")
        return 1


if __name__ == "__main__":
    # Evitar dos identidades de tipo RemoteSchedule cuando history_keys importa
    # app.history_kms desde una ejecución python -m.
    from .history_kms import main as canonical_main
    raise SystemExit(canonical_main())
