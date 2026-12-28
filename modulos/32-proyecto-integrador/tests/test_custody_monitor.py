"""Vigilancia v2.5: SQL y discos reales; metadatos de S3 simulados como v2.4."""
import fcntl
import os
from pathlib import Path
import tempfile
import threading
import time
import unittest
from http.server import HTTPServer
from urllib.request import urlopen
from urllib.error import HTTPError
from unittest.mock import patch

from app.agent_client import persist
from app.custody import ReplicaStore
from app.custody_binding import bind_sqlite
from app.custody_metrics import FILE, handler, render, validate
from app.custody_monitor import LOCK, collect, run_round
from app.history import History, drain
from app.log_reader import private_dir
from tests import test_history as fixture
from tests.test_resilience import ObservedDisk


class MonitorTest(unittest.TestCase):
    setUpClass = classmethod(fixture.HistoryTest.setUpClass.__func__)
    tearDownClass = classmethod(fixture.HistoryTest.tearDownClass.__func__)
    login = fixture.HistoryTest.login
    tick = fixture.HistoryTest.tick
    fill = fixture.HistoryTest.fill
    aged = fixture.HistoryTest.aged

    def setUp(self):
        fixture.HistoryTest.setUp(self)
        self.a = ObservedDisk(self.root / "a")
        self.b = ObservedDisk(self.root / "b")
        self.rep = ReplicaStore("a" * 32, self.a, self.b, True)
        self.key = self.storage[1]
        bind_sqlite(self.db, self.rep.binding)
        self.h = History(self.s, self.rep, self.key)
        self.metrics = self.root / "metrics"
        self.metrics.mkdir(mode=0o700)

    def factory(self):
        return self.s, self.rep, self.key

    def round(self):
        return run_round(self.metrics, self.factory)

    def body(self, now=None):
        with private_dir(self.metrics) as fd:
            return render(fd, now)

    def publish(self):
        self.aged()
        drain(self.s, self.t, self.rep, self.key)

    def test_pending_then_observed_and_inactive(self):
        self.aged()
        r = self.round()
        self.assertEqual(r["tenants"]["lab-a"]["state"], "EMPTY")
        self.assertGreater(r["tenants"]["lab-a"]["pending"], 0)
        self.assertEqual(r["tenants"]["lab-b"]["state"], "INACTIVE")
        drain(self.s, self.t, self.rep, self.key)
        r = self.round()
        self.assertEqual(r["tenants"]["lab-a"]["state"], "OBSERVED")
        self.assertIn('state="OBSERVED"} 1', self.body())
        self.assertIn("incomplete_tenants 1", self.body())
        self.assertNotIn("lab-a", self.body())
        self.assertNotIn(self.key, self.body())

    def test_replica_failure_and_expiring_and_hold(self):
        self.publish()
        self.b.until = int(time.time()) + 120
        self.assertEqual(self.round()["tenants"]["lab-a"]["state"], "EXPIRING")
        self.assertIn("sample_min_retention_seconds", self.body())
        self.b.off = True
        self.assertEqual(self.round()["tenants"]["lab-a"]["state"], "DEGRADED")
        self.a.off = True
        self.assertEqual(self.round()["tenants"]["lab-a"]["state"], "HOLD")
        self.assertIn('state="HOLD"} 1', self.body())
        self.a.off = False
        self.b.off = False
        obj = next(self.b.store.path.glob("*.enc"))
        raw = obj.read_bytes()
        obj.write_bytes(raw[:-1] + bytes([raw[-1] ^ 1]))
        self.assertEqual(self.round()["tenants"]["lab-a"]["state"], "HOLD")

    def test_missing_stale_future_corrupt_snapshot(self):
        self.assertIn("snapshot_valid 0", self.body())
        self.publish()
        o = self.round()
        for now in (o["started"] - 1, o["started"] + 181):
            body = self.body(now)
            self.assertIn("snapshot_fresh 0", body)
            self.assertNotIn("state=", body)
        (self.metrics / FILE).write_text("malformed")
        self.assertIn("snapshot_valid 0", self.body())

    def test_factory_error_overwrites_previous_observation(self):
        self.publish()
        self.round()
        def broken():
            raise OSError("secret must not escape")
        run_round(self.metrics, broken)
        body = self.body()
        self.assertIn('state="ERROR"} 2', body)
        self.assertNotIn("secret", body)
        self.assertIn('state="OBSERVED"} 0', body)

    def test_busy_lock_and_private_files(self):
        self.publish()
        self.round()
        before = (self.metrics / FILE).read_bytes()
        fd = os.open(self.metrics / LOCK, os.O_RDWR)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with self.assertRaises(BlockingIOError):
                self.round()
            self.assertEqual((self.metrics / FILE).read_bytes(), before)
        finally:
            os.close(fd)
        os.chmod(self.metrics / FILE, 0o644)
        self.assertIn("snapshot_valid 0", self.body())

    def test_partial_sample_never_complete(self):
        self.publish()
        # El oráculo de proyección se prueba por separado; no pretende generar 5 lotes.
        with patch("app.custody_monitor.scan", return_value=dict(
            state="OBSERVED", total_batches=5, scanned=4, pending=0,
            earliest_retention=int(time.time()) + 86400)):
            r = self.round()
        self.assertEqual(r["tenants"]["lab-a"]["scanned"], 4)
        self.assertIn("incomplete_tenants 2", self.body())

    def test_loopback_http_no_live_io(self):
        self.publish()
        self.round()
        with private_dir(self.metrics) as fd, HTTPServer(("127.0.0.1", 0), handler(fd)) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                base = "http://127.0.0.1:" + str(server.server_port)
                # Al apagar ambas réplicas el snapshot sigue siendo el anterior hasta la siguiente ronda.
                self.a.off = self.b.off = True
                with urlopen(base + "/metrics", timeout=3) as resp:
                    body = resp.read().decode()
                    self.assertEqual(resp.headers["Cache-Control"], "no-store")
                    self.assertIn('state="OBSERVED"} 1', body)
                with self.assertRaises(HTTPError) as error:
                    urlopen(base + "/metrics?x=1", timeout=3)
                self.assertEqual(error.exception.code, 404)
            finally:
                server.shutdown()
                thread.join(timeout=3)

    def test_invalid_counts_fail_closed(self):
        self.publish()
        o = self.round()
        o["tenants"]["lab-a"]["scanned"] = True
        persist(self.metrics / FILE, o)
        self.assertIn("snapshot_valid 0", self.body())


if __name__ == "__main__":
    unittest.main()
