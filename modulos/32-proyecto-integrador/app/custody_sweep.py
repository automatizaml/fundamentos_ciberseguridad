"""LAB32 v2.6. Un paso de inventario por empresa, con progreso local autenticado."""
import argparse
import fcntl
import hmac
import os
import time
from pathlib import Path

from .agent_client import persist
from .archive_tiers import integer, read_at, require, strict_json
from .crypto import canonical, mac, sha
from .custody_binding import binding, enforce
from .custody_monitor import open_sqlite
from .history import counts, snapshot
from .history_keys import enforce as enforce_key
from .history_schema import HISTORY_CAP, TENANTS, policy
from .log_reader import private_dir
from .resilience import LABELS, WARN_SECONDS, scan

PAGE = 4
MAX_PAGE = 32
MAX_BYTES = 64 * 1024 * 1024
TARGET_SECONDS = 3600
STALE_SECONDS = 180
DOMAIN = "lab32/custody-sweep/v1"


def signature(service, data):
    return mac(bytes.fromhex(service.keys["audit"]), [DOMAIN, data])


def load(fd, name, service, tenant, now):
    # Un enlace roto tampoco autoriza reinicialización.
    try:
        os.stat(name, dir_fd=fd, follow_symlinks=False)
    except FileNotFoundError:
        return None
    envelope = strict_json(read_at(fd, name, MAX_BYTES))
    data = envelope["data"]
    require(set(envelope) == {"data", "tag"}
            and hmac.compare_digest(envelope["tag"], signature(service, data))
            and data["tenant"] == tenant and data["version"] == 1
            and data["started"] <= data["updated"] <= now, "SWEEP_INVALID")
    return data


def inventory(c, tenant):
    p = policy(c, tenant)
    require(p is not None, "SWEEP_INACTIVE")
    stats = counts(c, tenant, p)
    require(stats["reconciled"] and stats["batches"] <= HISTORY_CAP, "SWEEP_COUNTS")
    rows = c.all("SELECT batch_id,tag,row_count FROM history_batch "
                 "WHERE tenant=? AND state='committed' ORDER BY committed,batch_id", (tenant,))
    require(len(rows) == stats["batches"] and sum(r["row_count"] for r in rows)
            == stats["indexed"], "SWEEP_INDEX")
    return {r["batch_id"]: r["tag"] for r in rows}, stats["pending"]


def schedule(entries):
    # La primera pasada conserva el orden SQL. En las demás cada lote aparece una vez.
    return sorted(entries, key=lambda bid: min(entries[bid]["until"], default=4102444801))


def record(entry, replicas):
    if any(replicas[k]["state"] not in ("ok", "expiring") for k in LABELS):
        return False
    versions = sha(canonical([replicas[k]["version_id"] for k in LABELS]))
    until = [replicas[k]["retain_until"] for k in LABELS]
    if entry["versions"] and (versions != entry["versions"] or
                               any(x < y for x, y in zip(until, entry["until"]))):
        return False
    entry.update(versions=versions, until=until)
    return True


def advance(service, store, key, tenant, data, now, size):
    with service.db.tx() as c:
        snapshot(c)
        service.ready(c)
        c.tenant(tenant)
        enforce(c, store)
        enforce_key(c, key)
        scope = binding(c)
        manifest, pending = inventory(c, tenant)
        if data is None:
            data = dict(version=1, tenant=tenant, binding=scope, cycle=0, entries={},
                        queue=[], failed=[], last_complete=None)
        entries = data["entries"]
        require(scope == data["binding"] and all(manifest.get(b) == e["tag"]
                for b, e in entries.items()), "SWEEP_MANIFEST_CHANGED")
        if not data["queue"]:
            for bid, tag in manifest.items():
                if bid not in entries:
                    entries[bid] = dict(tag=tag, versions=None, until=[])
            data.update(started=now, cycle=data["cycle"] + 1, queue=schedule(entries))
        queue = data["queue"]
        page = queue[:size]
        if page:
            result = scan(c, service, tenant, store, key, limit=size, now=now, batch_ids=page)
            failed = set(data["failed"])
            for row in result["records"]:
                bid = row["batch"]
                if record(entries[bid], row["replicas"]):
                    failed.discard(bid)
                else:
                    failed.add(bid)
            data.update(queue=queue[len(page):], failed=sorted(failed))
            if not data["queue"] and not failed:
                data["last_complete"] = now
        data.update(updated=now, pending=pending, deferred=len(manifest) - len(entries))
        return data


def summary(data, now):
    entries = data["entries"]
    total = len(entries)
    remaining = len(data["queue"])
    earliest = min((min(e["until"]) for e in entries.values() if e["until"]), default=None)
    age = now - data["started"]
    stale = now - data["updated"] > STALE_SECONDS
    overdue = age > TARGET_SECONDS
    if data["failed"] or (earliest is not None and earliest <= now):
        state = "HOLD"
    elif stale:
        state = "STALE"
    elif overdue:
        state = "OVERDUE"
    elif not total:
        state = "EMPTY"
    elif earliest is not None and earliest - now <= WARN_SECONDS:
        state = "EXPIRING"
    elif remaining:
        state = "PARTIAL"
    elif data["pending"] or data["deferred"]:
        state = "REVIEW"
    else:
        state = "COMPLETE"
    return dict(state=state, cycle=data["cycle"], target=total, verified=total - len(set(data["queue"]) | set(data["failed"])),
                remaining=remaining, failed=len(data["failed"]), deferred=data["deferred"],
                pending=data["pending"], age_seconds=age, stale=stale, overdue=overdue,
                last_complete=data["last_complete"],
                min_retention_seconds=None if earliest is None else earliest - now)


def step(context, tenant, directory, *, size=PAGE, clock=time.time, action="step"):
    require(tenant in TENANTS and integer(size, 1, MAX_PAGE)
            and action in ("init", "step", "status"), "SWEEP_OPTIONS")
    service, store, key = context
    name = tenant + ".sweep.json"
    with private_dir(directory) as fd:
        # Bloqueo cooperativo del directorio para serializar lectura, avance y reemplazo.
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        now = int(clock())
        data = load(fd, name, service, tenant, now)
        require((data is None) == (action == "init"), "SWEEP_INIT_REQUIRED")
        if action != "status":
            data = advance(service, store, key, tenant, data, now, size)
            envelope = dict(data=data, tag=signature(service, data))
            require(len(canonical(envelope)) <= MAX_BYTES, "SWEEP_SIZE")
            persist(Path(f"/proc/self/fd/{fd}") / name, envelope)
        end = int(clock())
        require(end >= now, "SWEEP_CLOCK")
        return summary(data, end)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "step", "status"))
    parser.add_argument("--dir", type=Path, required=True)
    parser.add_argument("--progress", type=Path, required=True)
    parser.add_argument("--tenant", choices=TENANTS, required=True)
    parser.add_argument("--size", type=int, default=PAGE)
    parser.add_argument("--authorized-disposable-linux-vm", action="store_true")
    args = parser.parse_args(argv)
    if os.getuid() == 0 or not args.authorized_disposable_linux_vm:
        parser.error("VM propia descartable, no root")
    try:
        require(args.dir.resolve() != args.progress.resolve(), "SEPARATE_PROGRESS")
        result = step(open_sqlite(args.dir), args.tenant, args.progress,
                      size=args.size, action=args.action)
        print(canonical(result).decode())
        if result["state"] == "COMPLETE":
            return 0
        return 1 if result["state"] == "HOLD" else 2
    except Exception:
        print('{"state":"HOLD"}')
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
