"""Prueba integrada de custodia. Solo dos directorios temporales y una SQLite nueva."""
import json
import secrets
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .assets import Assets
from .backup import ledger_export
from .cli import setup, credentials_path
from .crypto import load_keyring, sha
from .custody import ReplicaStore, Unavailable
from .custody_backup import create_bundle, restore_bundle
from .custody_binding import bind_sqlite
from .custody_ops import initialize, operate
from .custody_sweep import step
from .db import Database
from .history import History, drain, scrub
from .history_schema import TENANTS, install_sqlite
from .history_store import Store, prepare_storage
from .performance import require, summary
from .service import Service
from .siem import Siem, tick_tenant
from .siem_model import scenario


class LocalCopy(Store):
    """Archivos cifrados reales. Versión y retención simuladas, sin conexión S3."""
    def __init__(self, path):
        path.mkdir(mode=0o700)
        super().__init__(path)
        self.offline = set()
        self.until = int(time.time()) + 86400

    def get(self, tenant, bid):
        if tenant in self.offline:
            raise Unavailable("SIMULATED_OFFLINE")
        return super().get(tenant, bid)

    def observe(self, tenant, bid):
        blob = self.get(tenant, bid)
        return blob, dict(version_id="fixture-1", retain_until=self.until,
                          sha256=sha(blob), bytes=len(blob))


def populate(context, agents, clock, batches):
    shared, replicas, key = context
    barrier = threading.Barrier(2)

    def producer(tenant):
        service = Service(shared.db, shared.keys, clock=lambda: clock[tenant])
        latencies = []
        for seq in range(1, batches + 1):
            clock[tenant] = 1800000000 + 901 * (seq - 1)
            barrier.wait(timeout=15)
            started = time.perf_counter()
            ack = Siem(service).ingest(agents[tenant]["agent_token"],
                                       scenario(seq, clock[tenant], "normal"))
            require(not ack["duplicate"] and ack["sequence"] == seq, "INGEST")
            clock[tenant] += 901
            with service.db.tx(True) as c:
                service.ready(c)
                c.tenant(tenant, True)
                result = tick_tenant(service, c, tenant)
            require(result["events"] == result["pruned"] == 3 and not result["held"], "TICK")
            archived = drain(service, tenant, replicas, key)
            require(archived["rows"] == 3 and not archived["replay"], "ARCHIVE")
            latencies.append((time.perf_counter() - started) * 1000)
        return latencies

    def worker(tenant):
        try:
            return producer(tenant)
        except BaseException:
            barrier.abort()
            raise

    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(worker, TENANTS))
    elapsed = time.perf_counter() - start
    return elapsed, results


def verify_rows(history, token, own, other, count):
    require(own != other and not history.search(token, asset=other)["events"], "CROSS_TENANT")
    before = 2**53 - 1
    seen = []
    for _ in range((count + 49) // 50):
        page = history.search(token, before=before, limit=50)
        for row in page["events"]:
            require(row["asset"] == own and row["tier"] == "archived"
                    and row["integrity"] == "verified_local", "ROW_SCOPE")
            seen.append(row["event_no"])
        before = page["next_before"]
        if before is None:
            break
    require(before is None and seen == list(range(count, 0, -1)), "ROW_SEQUENCE")


def incident_drill(root, context, batches, size):
    root.mkdir(mode=0o700)
    work, metrics = root / "ops", root / "metrics"
    work.mkdir(mode=0o700)
    metrics.mkdir(mode=0o700)
    initialize(work)
    for t in TENANTS:
        directory = work / t
        directory.mkdir(mode=0o700)
        for i in range((batches + 31) // 32):
            page = step(context, t, directory, size=32, action="init" if not i else "step")
        require(page["state"] == "COMPLETE" and page["verified"] == batches, "INITIAL_SWEEP")

    def run():
        return operate(work, "run", metrics=metrics, factory=lambda: context, size=size)

    secondary = context[1].secondary
    secondary.offline.add("lab-a")
    fault = run()
    require(fault["critical"] == fault["active"] == 1 and not fault["unknown"], "FAILURE")
    book = operate(work, "list")
    require(set(book["active"]) == {"lab-a"}, "INCIDENT_ISOLATION")
    operate(work, "ack", identifier=book["active"]["lab-a"]["id"], reason="HOLD")
    secondary.offline.clear()
    started = time.perf_counter()
    pages = (batches + size - 1) // size
    for i in range(2 * pages - 1):
        state = run()
        if i < 2 * pages - 2:
            require(state["active"] == state["acknowledged"] == 1, "PREMATURE_CLOSE")
    require(state["complete"] == 2 and state["active"] == 0
            and state["verified"] == state["target"] == 2 * batches, "RECOVERY")
    events = operate(work, "list")["events"]
    require([e["action"] for e in events] == ["OPEN", "ACK", "RESOLVED"], "CASE_SEQUENCE")
    return dict(page_size=size, recovery_steps=2 * pages - 1, recovery_busy_seconds=round(time.perf_counter() - started, 5),
                affected_tenants=1, unaffected_tenants=1, incident_resolved=True)


def exercise(batches=129):
    require(type(batches) is int and 1 <= batches <= 256, "BATCH_LIMIT")
    with tempfile.TemporaryDirectory(prefix="lab32-integrated-") as tmp:
        root = Path(tmp)
        instance = root / "instance"
        setup(instance)
        keys = load_keyring(instance / "keys.json")
        creds = {r["login"]: r["password"] for r in json.loads(credentials_path(instance).read_text())}
        db = Database(sqlite_path=instance / "lab.db")
        install_sqlite(db)
        replicas = ReplicaStore(secrets.token_hex(16), LocalCopy(root / "a"), LocalCopy(root / "b"), True)
        bind_sqlite(db, replicas.binding)
        _, key = prepare_storage(instance)
        clock = {t: 1800000000 for t in TENANTS}
        svc = Service(db, keys, clock=lambda: max(clock.values()))
        history = History(svc, replicas, key)

        def login(t):
            name = t + "-manager"
            return svc.login(name, creds[name])["access_token"]

        agents = {}
        for t in TENANTS:
            token = login(t)
            agents[t] = Assets(svc).create(token, "load-fixture")
            history.configure(token, 0, 900, 128)
        context = svc, replicas, key
        elapsed, timings = populate(context, agents, clock, batches)
        for t, other in zip(TENANTS, reversed(TENANTS)):
            audit = scrub(svc, t, replicas, key)
            require(audit["verified_archived"] == 3 * batches and audit["pending"] == 0, "SCRUB")
            verify_rows(history, login(t), agents[t]["id"], agents[other]["id"], 3 * batches)
        drills = [incident_drill(root / f"size-{n}", context, batches, n) for n in (4, 16)]
        start = time.perf_counter()
        bundle = root / "bundle"
        backup = create_bundle(db, keys, key, replicas, bundle)
        ledger = ledger_export(db, keys)
        copied = time.perf_counter()
        for disk in (replicas.primary, replicas.secondary):
            disk.offline.update(TENANTS)
        recovered = restore_bundle(bundle, root / "candidate", backup["anchor"], ledger, keys, key)
        end = time.perf_counter()
        require(recovered["state"] == "RESTORE_PENDING" and recovered["objects"] == batches * 2
                and all(recovered["counts"][t]["verified_archived"] == 3 * batches for t in TENANTS),
                "RESTORE")
        return dict(tenants=2, producers=2, batches_per_tenant=batches, archived_rows=6 * batches,
                    pipeline_seconds=round(elapsed, 6), transaction_latency=summary(timings[0] + timings[1]),
                    per_producer_latency=[summary(x) for x in timings], isolation_checked=True,
                    backup_seconds=round(copied - start, 5), restore_seconds=round(end - copied, 5),
                    restored_objects=recovered["objects"], candidate=recovered["state"],
                    metadata="simulated", drills=drills)
