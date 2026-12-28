"""Ronda de vigilancia v2.5: sólo lectura, acotada, programable fuera de la API."""
import argparse
import fcntl
import os
import stat
import time
from pathlib import Path

from .agent_client import persist
from .archive_tiers import read_at, require, strict_json
from .crypto import validate_keyring
from .custody_binding import enforce
from .custody_metrics import FILE, SAMPLE_CAP, validate
from .db import Database
from .history import snapshot
from .history_keys import enforce as enforce_key
from .history_schema import TENANTS, policy
from .history_store import load_storage
from .log_reader import private_dir
from .resilience import scan
from .service import Service

LOCK = "custody-monitor.lock"


def unknown(state):
    return dict(state=state, total=None, scanned=None, pending=None, earliest_retention=None)


def observe(s, store, key, tenant, now):
    with s.db.tx() as c:
        snapshot(c)
        s.ready(c)
        c.tenant(tenant)
        enforce(c, store)
        enforce_key(c, key)
        if policy(c, tenant) is None:
            return unknown("INACTIVE")
        r = scan(c, s, tenant, store, key, limit=SAMPLE_CAP, now=now)
        return dict(state=r["state"], total=r["total_batches"], scanned=r["scanned"],
                    pending=r["pending"], earliest_retention=r["earliest_retention"])


def collect(factory, clock=time.time):
    started = int(clock())
    data = {t: unknown("ERROR") for t in TENANTS}
    try:
        s, store, key = factory()
    except Exception:
        pass  # Configuración inválida: publicar ERROR, nunca conservar un OK anterior.
    else:
        for t in TENANTS:
            try:
                # Una transacción por tenant; no hay snapshot global.
                data[t] = observe(s, store, key, t, started)
            except Exception:
                pass  # Sin detalles sensibles ni excepciones en la salida.
    return validate(dict(version=1, started=started, finished=int(clock()), tenants=data))


def run_round(directory, factory, clock=time.time):
    with private_dir(directory) as fd:
        lock = os.open(LOCK, os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC,
                       0o600, dir_fd=fd)
        try:
            st = os.fstat(lock)
            require(stat.S_ISREG(st.st_mode) and st.st_uid == os.getuid()
                    and st.st_nlink == 1 and not st.st_mode & 0o077, "MONITOR_LOCK")
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            value = collect(factory, clock)
            persist(Path(f"/proc/self/fd/{fd}") / FILE, value)
            return value
        finally:
            os.close(lock)


def open_sqlite(root):
    with private_dir(root) as fd:
        keys = validate_keyring(strict_json(read_at(fd, "keys.json", 32768)))
        path = root / "lab.db"
        st = path.lstat()
        require(stat.S_ISREG(st.st_mode) and st.st_uid == os.getuid()
                and st.st_nlink == 1 and not st.st_mode & 0o077, "PRIVATE_DB")
        store, key = load_storage(root, write=False)
    return Service(Database(sqlite_path=path), keys), store, key


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dir", type=Path, required=True)
    p.add_argument("--metrics-dir", type=Path, required=True)
    p.add_argument("--authorized-disposable-linux-vm", action="store_true")
    a = p.parse_args()
    if os.getuid() == 0 or not a.authorized_disposable_linux_vm:
        p.error("VM propia descartable, no root")
    try:
        require(a.dir.resolve() != a.metrics_dir.resolve(), "SEPARATE_METRICS_DIR")
        value = run_round(a.metrics_dir, lambda: open_sqlite(a.dir))
        # Código 2 indica una ronda publicada con advertencia o fallo;
        # no incluye IDs, claves, rutas, contenido ni credenciales.
        clean = all(v["state"] == "OBSERVED" and v["scanned"] == v["total"]
                    and v["pending"] == 0 for v in value["tenants"].values())
        print("CUSTODY_ROUND_OK" if clean else "CUSTODY_ROUND_REVIEW")
        return 0 if clean else 2
    except Exception:
        print("HOLD_CUSTODY_MONITOR")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
