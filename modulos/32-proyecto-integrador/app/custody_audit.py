"""Comparación periódica de recibos completos en LAB32, independiente del muestreo."""
import argparse
import os
import sys
from pathlib import Path

from .archive_tiers import read_at, require
from .custody_monitor import open_sqlite
from .history_schema import TENANTS
from .log_reader import private_dir
from .resilience import MAX_REPORT, compare, parse, report


def capture(service, store, key, tenant, directory):
    """Crear una referencia una sola vez. El custodio conserva el ancla aparte."""
    require(tenant in TENANTS, "BASELINE_TENANT")
    blob, anchor = report(service, tenant, store, key)
    baseline = parse(blob, anchor, service.keys["audit"])
    require(baseline["state"] == "OBSERVED" and not baseline["pending"],
            "BASELINE_NOT_READY")
    with private_dir(directory) as fd:
        raw = os.open(tenant + ".receipt", os.O_WRONLY | os.O_CREAT | os.O_EXCL |
                      os.O_NOFOLLOW | os.O_CLOEXEC, 0o600, dir_fd=fd)
        with os.fdopen(raw, "wb") as out:
            out.write(blob)
            out.flush()
            os.fsync(out.fileno())
        os.fsync(fd)
    return anchor


def check(service, store, key, tenant, directory, anchor):
    require(tenant in TENANTS, "BASELINE_TENANT")
    with private_dir(directory) as fd:
        blob = read_at(fd, tenant + ".receipt", MAX_REPORT)
    old = parse(blob, anchor, service.keys["audit"])
    require(old["tenant"] == tenant and old["state"] == "OBSERVED"
            and not old["pending"] and old["records"], "BASELINE_SCOPE")
    current, digest = report(service, tenant, store, key)
    new = parse(current, digest, service.keys["audit"])
    delta = compare(old, new)
    # Una incorporación carece de referencia previa hasta revisión independiente.
    if delta["new_batches"] or new["pending"] or new["state"] != "OBSERVED":
        return "REVIEW"
    return "MATCH"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("capture", "check"))
    parser.add_argument("--dir", type=Path, required=True)
    parser.add_argument("--receipts", type=Path, required=True)
    parser.add_argument("--tenant", choices=TENANTS, required=True)
    parser.add_argument("--authorized-disposable-linux-vm", action="store_true")
    args = parser.parse_args(argv)
    if not args.authorized_disposable_linux_vm or os.getuid() == 0:
        parser.error("VM propia descartable, no root")
    try:
        require(args.dir.resolve() != args.receipts.resolve(), "SEPARATE_RECEIPTS")
        context = open_sqlite(args.dir)
        if args.action == "capture":
            print(capture(*context, args.tenant, args.receipts))
            return 0
        anchor = sys.stdin.read(66).removesuffix("\n")
        result = check(*context, args.tenant, args.receipts, anchor)
        print("CUSTODY_AUDIT_" + result)
        return 0 if result == "MATCH" else 2
    except Exception:
        print("CUSTODY_AUDIT_HOLD")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
