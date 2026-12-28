"""LAB32 v2.8. Medición reproducible en procesos Linux locales y descartables."""
import argparse
import json
import os
import platform
from pathlib import Path
import sqlite3
import statistics
import subprocess
import sys
import time

from .performance import PROFILES, local, plan, require

CASES = (*PROFILES, "custody")
FIELDS = ("wall_seconds", "cpu_seconds", "cpu_one_core_pct", "peak_rss_mib",
          "rows_per_second", "p95_ms")


def check_ingest(profile, data):
    agents, waves = plan(profile)
    batches = 2 * agents * waves
    require(data["profile"] == profile and data["mode"] == "sqlite"
            and data["tenants"] == 2 and data["assets"] == 2 * agents
            and data["batches"] == batches and data["pending"] == 0
            and data["verified_rows"] == data["indexed_rows"] == batches * 3
            and data["replayed_batches"] == 2 * agents * ((waves + 3) // 4),
            "INGEST_ACCEPTANCE")


def peak_mib():
    # VmHWM se reinicia al ejecutar el intérprete del hijo en Linux.
    for line in Path("/proc/self/status").read_text().splitlines():
        if line.startswith("VmHWM:"):
            return round(int(line.split()[1]) / 1024, 2)
    raise RuntimeError("NO_PROCESS_HIGH_WATER_MARK")


def measure(case):
    if case == "custody":
        from .custody_load import exercise
    start = time.perf_counter()
    baseline = time.process_time()
    if case == "custody":
        data = exercise()
        duration, rows = data["pipeline_seconds"], data["archived_rows"]
        p95 = data["transaction_latency"]["p95_ms"]
    else:
        data = local(case)
        check_ingest(case, data)
        duration, rows = data["elapsed_seconds"], data["verified_rows"]
        p95 = data["ack_latency"]["p95_ms"]
    cpu = time.process_time() - baseline
    wall = time.perf_counter() - start
    return dict(case=case, wall_seconds=round(wall, 5), cpu_seconds=round(cpu, 5),
                cpu_one_core_pct=round(100 * cpu / wall, 2),
                peak_rss_mib=peak_mib(),
                rows_per_second=round(rows / duration, 2), p95_ms=p95, detail=data)


def aggregate(samples):
    return {key: dict(median=round(statistics.median(s[key] for s in samples), 4),
                      low=min(s[key] for s in samples), high=max(s[key] for s in samples))
            for key in FIELDS}


def suite(cases, repeat):
    results = {case: [] for case in cases}
    for i in range(repeat):
        for case in cases:
            child = subprocess.run([sys.executable, "-m", "app.acceptance28", "--child", case,
                                    "--authorized-disposable-linux-vm"],
                                   capture_output=True, text=True, timeout=240)
            require(child.returncode == 0, "CASE_" + case.upper())
            sample = json.loads(child.stdout)
            require(sample["case"] == case, "CASE_MISMATCH")
            results[case].append(sample)
    return dict(version="2.8", scope="synthetic_local_sqlite_linux", repeats=repeat,
                python=platform.python_version(), machine=platform.machine(),
                sqlite=sqlite3.sqlite_version, samples=results,
                summary={k: aggregate(v) for k, v in results.items()})


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--authorized-disposable-linux-vm", action="store_true")
    p.add_argument("--repeat", type=int, choices=(1, 3, 5), default=3)
    g = p.add_mutually_exclusive_group()
    g.add_argument("--case", choices=(*CASES, "ingest", "all"), default="all")
    g.add_argument("--child", choices=CASES, help=argparse.SUPPRESS)
    a = p.parse_args(argv)
    if not a.authorized_disposable_linux_vm or sys.platform != "linux" or os.getuid() == 0:
        p.error("Linux propio descartable, usuario sin privilegios")
    cases = CASES if a.case == "all" else tuple(PROFILES) if a.case == "ingest" else (a.case,)
    try:
        result = measure(a.child) if a.child else suite(cases, a.repeat)
        print(json.dumps(result, sort_keys=True, allow_nan=False, indent=2))
        return 0
    except Exception as exc:
        print("HOLD_ACCEPTANCE", type(exc).__name__, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
