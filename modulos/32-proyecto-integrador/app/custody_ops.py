"""Operación local de recorridos LAB32. Un incidente por empresa hasta cobertura sana."""
import argparse
import fcntl
import os
import time
from pathlib import Path

from .agent_client import persist
from .archive_tiers import read_at, require, strict_json
from .crypto import canonical
from .custody_metrics import SWEEP_FILE, validate_sweep
from .custody_monitor import open_sqlite
from .custody_sweep import MAX_PAGE, PAGE, step
from .history_schema import TENANTS
from .log_reader import private_dir

BOOK = "incidents.json"
CRITICAL = {"HOLD", "STALE", "OVERDUE"}
WARNING = {"REVIEW", "EMPTY", "EXPIRING"}
LIMIT = 100


def event(book, case, action, now):
    book["events"].append(dict(case, action=action, at=now))
    book["events"] = book["events"][-LIMIT:]


def observe(book, tenant, state, now):
    require(state in CRITICAL | WARNING | {"PARTIAL", "COMPLETE"}, "OPS_STATE")
    case = book["active"].get(tenant)
    if state == "PARTIAL":
        return
    if state == "COMPLETE":
        if case:
            event(book, case, "RESOLVED", now)
            del book["active"][tenant]
        return
    if case is None:
        book["seq"] += 1
        case = dict(id=book["seq"], tenant=tenant, opened=now, reason=state, ack=False)
        book["active"][tenant] = case
        event(book, case, "OPEN", now)
    elif case["reason"] != state:
        # Una condición nueva requiere otra revisión, aun con el mismo identificador.
        case.update(reason=state, ack=False)
        event(book, case, "CHANGED", now)


def acknowledge(book, identifier, reason, now):
    for case in book["active"].values():
        if case["id"] == identifier and case["reason"] == reason:
            if not case["ack"]:
                case["ack"] = True
                event(book, case, "ACK", now)
            return
    raise ValueError("OPS_CASE_CHANGED")


def read_book(fd):
    book = strict_json(read_at(fd, BOOK, 131072))
    require(book["version"] == 1 and set(book["active"]) <= set(TENANTS)
            and len(book["events"]) <= LIMIT and type(book["seq"]) is int, "OPS_BOOK")
    for tenant, case in book["active"].items():
        require(case["tenant"] == tenant and type(case["ack"]) is bool
                and case["reason"] in CRITICAL | WARNING and 0 < case["id"] <= book["seq"],
                "OPS_CASE")
    return book


def save(fd, name, data):
    persist(Path(f"/proc/self/fd/{fd}") / name, data)


def initialize(work):
    with private_dir(work) as fd:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            os.stat(BOOK, dir_fd=fd, follow_symlinks=False)
        except FileNotFoundError:
            save(fd, BOOK, dict(version=1, seq=0, events=[], active={}, updated=0))
            return
        raise ValueError("OPS_EXISTS")


def operate(work, action, *, metrics=None, factory=None, identifier=None, reason=None,
            clock=time.time, progress=None, size=PAGE):
    with private_dir(work) as fd:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        book = read_book(fd)
        if action == "list":
            return book
        now = int(clock())
        require(now >= book["updated"], "OPS_CLOCK")
        if action == "ack":
            acknowledge(book, identifier, reason, now)
            book["updated"] = now
            save(fd, BOOK, book)
            return {"acknowledged": identifier}
        require(type(size) is int and 1 <= size <= MAX_PAGE, "OPS_SIZE")
        require(action == "run" and metrics.resolve() != work.resolve(), "OPS_ACTION")
        with private_dir(metrics) as mfd:
            # El exportador conserva la ronda anterior durante el trabajo.
            # Si el proceso muere, la frescura caduca desde su inicio original.
            rows = []
            try:
                context = factory()
            except Exception:
                context = None
            for tenant in TENANTS:
                try:
                    require(context is not None, "OPS_CONFIG")
                    folder = progress[tenant] if progress else work / tenant
                    page = step(context, tenant, folder, clock=clock, size=size)
                except Exception:
                    page = dict(state="HOLD", verified=0, target=0)
                rows.append(page)
                observe(book, tenant, page["state"], now)
            end = int(clock())
            cases = list(book["active"].values())
            snapshot = validate_sweep(dict(
                started=now, finished=end,
                active=len(cases), acknowledged=sum(c["ack"] for c in cases),
                critical=sum(c["reason"] in CRITICAL for c in cases),
                partial=sum(r["state"] == "PARTIAL" for r in rows),
                complete=sum(r["state"] == "COMPLETE" for r in rows),
                unknown=sum("cycle" not in r for r in rows),
                verified=sum(r["verified"] for r in rows),
                target=sum(r["target"] for r in rows)))
            book["updated"] = end
            save(fd, BOOK, book)
            save(mfd, SWEEP_FILE, snapshot)
            return snapshot


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "run", "list", "ack"))
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--dir", type=Path)
    parser.add_argument("--metrics-dir", type=Path)
    parser.add_argument("--progress-a", type=Path)
    parser.add_argument("--progress-b", type=Path)
    parser.add_argument("--size", type=int, choices=range(1, MAX_PAGE + 1), default=PAGE)
    parser.add_argument("--id", type=int)
    parser.add_argument("--reason", choices=sorted(CRITICAL | WARNING))
    parser.add_argument("--authorized-disposable-linux-vm", action="store_true")
    a = parser.parse_args(argv)
    if not a.authorized_disposable_linux_vm or os.getuid() == 0:
        parser.error("VM propia descartable, no root")
    try:
        if a.action == "init":
            initialize(a.work)
            return 0
        progress = None
        if a.action == "run":
            paths = [p.resolve() for p in (a.dir, a.metrics_dir, a.work)]
            if a.progress_a or a.progress_b:
                progress = {"lab-a": a.progress_a, "lab-b": a.progress_b}
                paths.extend(p.resolve() for p in progress.values())
            require(len(set(paths)) == len(paths) and not any(x in y.parents for x in paths for y in paths),
                    "OPS_SEPARATE")
        result = operate(a.work, a.action, metrics=a.metrics_dir, factory=lambda: open_sqlite(a.dir),
                         identifier=a.id, reason=a.reason, progress=progress, size=a.size)
        print(canonical(result).decode())
        return 3 if result.get("critical") else 0
    except Exception:
        print("HOLD_CUSTODY_OPS")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
