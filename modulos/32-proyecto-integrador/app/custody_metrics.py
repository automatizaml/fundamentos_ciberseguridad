"""Exportador de custodia: sólo snapshot local agregado, sin acceso a SQL/S3."""
import argparse
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from .archive_tiers import read_at, require, strict_json
from .history_schema import TENANTS, HISTORY_CAP, OUTBOX_CAP
from .log_reader import private_dir

FILE = "custody-metrics.json"
STATES = ("OBSERVED", "EMPTY", "EXPIRING", "DEGRADED", "HOLD", "INACTIVE", "ERROR")
FRESH = 180
SAMPLE_CAP = 4
MAX_STAMP = 4102444800


def bounded(x, maximum):
    return type(x) is int and 0 <= x <= maximum


def validate(value):
    require(isinstance(value, dict) and set(value) == {"version", "started", "finished", "tenants"}
            and type(value["version"]) is int and value["version"] == 1
            and bounded(value["started"], MAX_STAMP) and bounded(value["finished"], MAX_STAMP)
            and value["started"] <= value["finished"], "MONITOR_SNAPSHOT")
    tenants = value["tenants"]
    require(isinstance(tenants, dict) and set(tenants) == set(TENANTS), "MONITOR_TENANTS")
    for v in tenants.values():
        require(isinstance(v, dict) and set(v) == {"state", "total", "scanned", "pending", "earliest_retention"}
                and v["state"] in STATES, "MONITOR_STATE")
        if v["state"] in ("ERROR", "INACTIVE"):
            require(all(v[k] is None for k in ("total", "scanned", "pending", "earliest_retention")), "MONITOR_UNKNOWN")
            continue
        require(bounded(v["total"], HISTORY_CAP) and bounded(v["scanned"], SAMPLE_CAP)
                and v["scanned"] == min(v["total"], SAMPLE_CAP)
                and bounded(v["pending"], OUTBOX_CAP), "MONITOR_COUNTS")
        require((v["state"] == "EMPTY") == (v["total"] == 0), "MONITOR_EMPTY")
        end = v["earliest_retention"]
        if end is not None:
            require(bounded(end, MAX_STAMP) and end >= value["started"] and v["scanned"] > 0, "MONITOR_RETENTION")
        require(v["state"] not in ("OBSERVED", "DEGRADED", "EXPIRING") or end is not None, "MONITOR_NO_RECEIPT")
        require(v["state"] != "EMPTY" or end is None, "MONITOR_EMPTY_RETENTION")
    return value


def gauges(values):
    return "\n".join(f"# TYPE lab32_custody_{name} gauge\nlab32_custody_{name} {v}" for name, v in values) + "\n"


def render(fd, now=None):
    now = int(time.time()) if now is None else now
    try:
        o = validate(strict_json(read_at(fd, FILE, 8192)))
    except Exception:
        return gauges([("snapshot_valid", 0), ("snapshot_fresh", 0)])
    # La frescura empieza en el inicio, no cuando termina el último GET.
    age = now - o["started"]
    fresh = 0 <= age <= FRESH and o["finished"] <= now
    out = gauges([("snapshot_valid", 1), ("snapshot_fresh", int(fresh)),
                  ("snapshot_age_seconds", age)])
    if not fresh:
        return out
    data = list(o["tenants"].values())
    known = [v for v in data if v["total"] is not None]
    ends = [v["earliest_retention"] for v in known if v["earliest_retention"] is not None]
    out += "# TYPE lab32_custody_tenants gauge\n"
    out += "".join(f'lab32_custody_tenants{{state="{state}"}} {sum(v["state"] == state for v in data)}\n'
                   for state in STATES)
    out += gauges([("sampled_batches", sum(v["scanned"] for v in known)),
                   ("known_batches", sum(v["total"] for v in known)),
                   ("incomplete_tenants", sum(v["scanned"] < v["total"] for v in known) + len(data) - len(known)),
                   ("known_pending_events", sum(v["pending"] for v in known)),
                   ("round_duration_seconds", o["finished"] - o["started"])])
    if ends:
        out += gauges([("sample_min_retention_seconds", min(ends) - now)])
    return out


SWEEP_FILE = "sweep-summary.json"


def validate_sweep(o):
    counts = ("active", "acknowledged", "critical", "partial", "complete", "unknown")
    require(isinstance(o, dict) and set(o) == set(counts) | {"started", "finished", "verified", "target"}
            and bounded(o["started"], MAX_STAMP) and bounded(o["finished"], MAX_STAMP)
            and o["started"] <= o["finished"]
            and all(bounded(o[k], len(TENANTS)) for k in counts)
            and max(o["acknowledged"], o["critical"]) <= o["active"]
            and o["unknown"] <= o["critical"]
            and o["active"] + o["complete"] <= len(TENANTS)
            and o["complete"] + o["partial"] + o["unknown"] <= len(TENANTS)
            and o["active"] + o["complete"] + o["partial"] >= len(TENANTS)
            and bounded(o["target"], len(TENANTS) * HISTORY_CAP)
            and bounded(o["verified"], o["target"])
            and (not o["complete"] or o["target"] >= o["complete"])
            and (o["complete"] != len(TENANTS) or o["verified"] == o["target"]),
            "OPS_SUMMARY")
    return o


def render_sweep(fd, now):
    try:
        o = validate_sweep(strict_json(read_at(fd, SWEEP_FILE, 4096)))
        require(o["finished"] <= now <= o["started"] + FRESH, "OPS_STALE")
    except Exception:
        return gauges([("sweep_fresh", 0)])
    keys = ("active", "acknowledged", "critical", "partial", "complete", "unknown")
    values = [("sweep_fresh", 1)] + [("sweep_" + k, o[k]) for k in keys]
    if not o["unknown"]:
        values.extend([("sweep_verified", o["verified"]), ("sweep_target", o["target"])])
    return gauges(values)


def handler(fd, clock=time.time):
    class Handler(BaseHTTPRequestHandler):
        def setup(self):
            self.request.settimeout(2)
            super().setup()
        def log_message(self, *_):
            pass
        def do_GET(self):
            if self.path != "/metrics":
                self.send_error(404)
                return
            now = int(clock())
            body = (render(fd, now) + render_sweep(fd, now)).encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; version=0.0.4; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
    return Handler


def main():
    import os
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--metrics-dir", type=Path, required=True)
    p.add_argument("--authorized-disposable-linux-vm", action="store_true")
    a = p.parse_args()
    if os.getuid() == 0 or not a.authorized_disposable_linux_vm:
        p.error("VM propia descartable, no root")
    try:
        with private_dir(a.metrics_dir) as fd, HTTPServer(("127.0.0.1", 9472), handler(fd)) as server:
            server.serve_forever()
    except KeyboardInterrupt:
        return 0
    except Exception:
        print("HOLD_CUSTODY_EXPORTER")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
