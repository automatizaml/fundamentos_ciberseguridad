"""LAB32 3.0 RC1. Consola local del laboratorio SQLite, solo datos sintéticos."""
import argparse
import fcntl
import json
import os
import re
import secrets
import socket
import ssl
import stat
import sys
import tempfile
import threading
import time
from contextlib import contextmanager
from pathlib import Path

import httpx
import uvicorn

from .agent_client import persist, private_read
from .api import create_app
from .assets import Assets
from .cli import credentials_path, setup
from .crypto import validate_keyring, write_private
from .db import Database
from .history import History, drain
from .history_schema import TENANTS, install_sqlite
from .history_store import load_storage, prepare_storage
from .log_reader import private_dir
from .service import Service
from .siem import Siem
from .siem_model import scenario
from .siem_worker import cycle
from .tls_lab import generate

VERSION = b"LAB32-local-3.0-rc1"
HOST = "127.0.0.1"


def check(value, message):
    if not value:
        raise RuntimeError(message)


def read(path):
    return json.loads(private_read(path, 32768))


def manager(root, tenant):
    return next(r for r in read(credentials_path(root / "instance"))
                if r["login"] == tenant + "-manager")


def context(root):
    instance = root / "instance"
    with private_dir(instance):
        db = instance / "lab.db"
        info = db.lstat()
        check(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_uid == os.getuid()
              and not info.st_mode & 0o077, "BD_PRIVADA")
        check(not any(os.path.lexists(instance / f"history.s3.{mode}.json")
                      for mode in ("read", "write")), "SOLO_LOCAL")
        keys = validate_keyring(read(instance / "keys.json"))
        storage = load_storage(instance)
        with private_dir(instance / "history"):
            return Service(Database(sqlite_path=db), keys), storage


def prepare(root):
    root.mkdir(mode=0o700, parents=True, exist_ok=False)
    instance = root / "instance"
    setup(instance)
    prepare_storage(instance)
    service, storage = context(root)
    install_sqlite(service.db)
    # Precargar tres filas históricas y dejar una tanda reciente para el trabajador.
    start = int(time.time())
    past = Service(service.db, service.keys, clock=lambda: start - 1000)
    for tenant in TENANTS:
        account = manager(root, tenant)
        token = past.login(account["login"], account["password"])["access_token"]
        asset = Assets(past).create(token, "Equipo de demostración")
        History(past, *storage).configure(token, 0, 900, 128)
        Siem(past).ingest(asset["agent_token"], scenario(1, past.now(), "normal"))
        Siem(past).tick(token)
        past.logout(token)
    cycle(Service(service.db, service.keys, clock=lambda: start - 15))
    for tenant in TENANTS:
        check(drain(service, tenant, *storage)["rows"] == 3, "ARCHIVO_INICIAL")
        account = manager(root, tenant)
        token = service.login(account["login"], account["password"])["access_token"]
        asset = Assets(service).create(token, "Aplicación de demostración")
        Siem(service).ingest(asset["agent_token"], scenario(1, service.now(), "auth_burst"))
        service.logout(token)
    write_private(root / "format", VERSION)


@contextmanager
def opened(root):
    with private_dir(root) as fd:
        check(private_read(root / "format", 128) == VERSION, "FORMATO")
        yield fd


def locked(fd):
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        return True
    fcntl.flock(fd, fcntl.LOCK_UN)
    return False


def current(root):
    value = read(root / "active.json")
    check(re.fullmatch("[0-9a-f]{32}", value["id"]) and
          type(value["port"]) is int and 1024 <= value["port"] <= 65535, "ESTADO")
    return value


def inspect(root):
    with opened(root) as fd:
        if not locked(fd):
            return {"estado": "DETENIDO"}
        run = current(root)
        beat = read(root / "worker.json")
        check(beat["id"] == run["id"] and 0 <= time.time() - beat["at"] <= 30
              and beat["healthy"], "TRABAJADOR")
        base = f"https://{HOST}:{run['port']}"
        ca = ssl.create_default_context(cadata=private_read(root / "ca.pem", 16384).decode())
        with httpx.Client(base_url=base, verify=ca, timeout=3, trust_env=False) as client:
            check(client.get("/live").json() == {"status": "live"} and
                  client.get("/ready").json() == {"status": "ready"} and
                  "LAB32" in client.get("/").text, "HTTPS")
        check(locked(fd) and current(root) == run, "REINICIO")
        return {"estado": "LISTO", "url": base, "trabajador": "activo",
                "rondas": beat["round"], "eventos_procesados": beat["events"]}


def request_stop(root):
    with opened(root) as fd:
        if not locked(fd):
            return
        run = current(root)
        persist(root / "stop.json", run)
        for _ in range(200):
            if not locked(fd) or current(root) != run:
                return
            time.sleep(.1)
        raise RuntimeError("DETENCION_PENDIENTE")


def start(root, port):
    with opened(root) as fd, socket.socket() as sock:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind((HOST, port))
        port = sock.getsockname()[1]
        service, storage = context(root)
        run = {"port": port, "id": secrets.token_hex(16)}
        base = f"https://{HOST}:{port}"
        with tempfile.TemporaryDirectory(dir=root) as tmp:
            tls = Path(tmp) / "tls"
            generate(tls)
            temp_ca = Path(tmp) / "ca.pem"
            write_private(temp_ca, private_read(tls / "ca.pem", 16384))
            os.replace(temp_ca, root / "ca.pem")
            persist(root / "active.json", run)
            api = create_app(service, web_origins={base}, history_storage=storage)
            server = uvicorn.Server(uvicorn.Config(api, host=HOST, port=port, access_log=False,
                proxy_headers=False, log_level="warning", ssl_certfile=str(tls / "server.pem"),
                ssl_keyfile=str(tls / "server-key.pem"), timeout_graceful_shutdown=5))
            stop = threading.Event()
            failed = threading.Event()

            def worker():
                events = rounds = 0
                try:
                    while not stop.is_set():
                        if (root / "stop.json").exists() and read(root / "stop.json") == run:
                            server.should_exit = True
                            return
                        result = cycle(service, stop)
                        for tenant in TENANTS:
                            drain(service, tenant, *storage)
                        rounds += 1
                        events += result["events"]
                        healthy = not (result["failed"] or result["clock"] or result["busy"])
                        persist(root / "worker.json", dict(id=run["id"], at=int(time.time()),
                                round=rounds, healthy=healthy, events=events))
                        stop.wait(1)
                except Exception:
                    failed.set()
                    server.should_exit = True

            thread = threading.Thread(target=worker)
            thread.start()
            try:
                print("Inicio local", base, flush=True)
                server.run(sockets=[sock])
            finally:
                stop.set()
                thread.join()
            check(not failed.is_set() and server.started, "SERVICIO")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("preparar", "iniciar", "estado", "detener", "usuario"))
    parser.add_argument("--authorized-disposable-linux-vm", action="store_true")
    parser.add_argument("--tenant", choices=TENANTS, default="lab-a")
    parser.add_argument("--port", type=int, default=9443)
    args = parser.parse_args(argv)
    if (not args.authorized_disposable_linux_vm or os.getuid() == 0 or
            not sys.platform.startswith("linux") or not 1024 <= args.port <= 65535):
        parser.error("Solo Linux propio descartable, sin privilegios y puerto local 1024–65535")
    os.umask(0o077)
    root = Path.home() / ".lab32-rc1"
    try:
        if args.action == "preparar":
            prepare(root)
            print("LAB32 preparado. Los datos quedan en ~/.lab32-rc1")
        elif args.action == "iniciar":
            start(root, args.port)
        elif args.action == "estado":
            status = inspect(root)
            print(json.dumps(status, ensure_ascii=False))
            return 0 if status["estado"] == "LISTO" else 3
        elif args.action == "detener":
            request_stop(root)
            print("DETENIDO")
        else:
            check(sys.stdout.isatty(), "TERMINAL_PRIVADA")
            with opened(root):
                user = manager(root, args.tenant)
                print("Usuario", user["login"])
                print("Contraseña de demostración", user["password"])
        return 0
    except KeyboardInterrupt:
        return 0
    except FileExistsError:
        print("HOLD · ya existe una instalación. Se ha conservado.")
    except FileNotFoundError:
        print("HOLD · falta un archivo o la instalación está incompleta.")
    except BlockingIOError:
        print("HOLD · otra instancia mantiene el bloqueo.")
    except Exception as exc:
        print("HOLD ·", type(exc).__name__, "· revisar guía 3.0")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
