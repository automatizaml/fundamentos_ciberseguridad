"""LAB32 v2.7. Pruebas de incidentes con recorridos, HTTP y archivos locales."""
import fcntl
import threading
import time
import unittest
from http.server import HTTPServer
from unittest.mock import patch
from urllib.request import urlopen

from app import custody_ops as ops
from app.archive_tiers import ArchiveError
from app.custody_metrics import SWEEP_FILE, handler, render_sweep
from app.custody_sweep import step
from app.log_reader import private_dir
from tests import test_custody_monitor as monitor


class OpsTest(unittest.TestCase):
    fixture = monitor.MonitorTest
    setUpClass = classmethod(fixture.setUpClass.__func__)
    tearDownClass = classmethod(fixture.tearDownClass.__func__)
    login, tick, fill, aged = fixture.login, fixture.tick, fixture.fill, fixture.aged
    factory = fixture.factory

    def setUp(self):
        self.fixture.setUp(self)
        self.fixture.publish(self)
        self.work = self.root / "ops"
        self.work.mkdir(mode=0o700)
        ops.initialize(self.work)
        self.now_ops = int(time.time())
        self.a_dir = self.work / "lab-a"
        self.a_dir.mkdir(mode=0o700)
        step(self.factory(), "lab-a", self.a_dir, action="init", clock=self.clock)

    def clock(self):
        return self.now_ops

    def op(self, action="run", **kwargs):
        return ops.operate(self.work, action, metrics=self.metrics, clock=self.clock,
                           factory=kwargs.pop("factory", self.factory), **kwargs)

    def body(self, delta=0):
        with private_dir(self.metrics) as fd:
            return render_sweep(fd, self.clock() + delta)

    def test_missing_tenant_does_not_mask_first_or_invent_coverage(self):
        r = self.op()
        self.assertEqual((r["critical"], r["unknown"], r["complete"]), (1, 1, 1))
        self.assertNotIn("sweep_verified", self.body())
        self.assertFalse((self.work / "lab-b").exists())
        self.assertEqual(list(self.op("list")["active"]), ["lab-b"])

    def test_open_ack_dedup_change_and_resolve(self):
        self.op()
        self.op()
        case = self.op("list")["active"]["lab-b"]
        for _ in range(2):
            self.op("ack", identifier=case["id"], reason="HOLD")
        self.assertEqual(self.op()["acknowledged"], 1)
        with patch.object(ops, "step", return_value=dict(state="PARTIAL", cycle=1, verified=1, target=2)):
            self.assertEqual(self.op()["critical"], 1)
        with patch.object(ops, "step", return_value=dict(state="EXPIRING", cycle=1, verified=1, target=1)):
            self.assertEqual(self.op()["acknowledged"], 0)
        with self.assertRaises(ValueError):
            self.op("ack", identifier=case["id"], reason="HOLD")
        with patch.object(ops, "step", return_value=dict(state="COMPLETE", cycle=2, verified=1, target=1)):
            self.assertEqual(self.op()["active"], 0)
        book = self.op("list")
        self.assertEqual([e["action"] for e in book["events"] if e["tenant"] == "lab-b"],
                         ["OPEN", "ACK", "CHANGED", "RESOLVED"])
        self.op()
        self.assertGreater(self.op("list")["active"]["lab-b"]["id"], case["id"])

    def test_factory_failure_and_no_disclosure(self):
        def broken():
            raise OSError("sensitive fixture")
        self.assertEqual(self.op(factory=broken)["critical"], 2)
        for value in ("lab-a", "lab-b", "sensitive", self.key):
            self.assertNotIn(value, self.body())
        self.assertNotIn("sensitive", str(self.op("list")))

    def test_real_replica_failure_and_recovery(self):
        self.b.off = True
        self.assertEqual(self.op()["critical"], 2)
        self.b.off = False
        self.assertEqual(self.op()["critical"], 1)
        self.assertEqual(self.op("list")["events"][-1]["action"], "RESOLVED")

    def test_export_http_without_storage(self):
        self.op()
        with private_dir(self.metrics) as fd, HTTPServer(("127.0.0.1", 0), handler(fd, self.clock)) as server:
            server.timeout = 3
            with patch.object(ops, "step", side_effect=AssertionError):
                thread = threading.Thread(target=server.handle_request)
                thread.start()
                with urlopen("http://127.0.0.1:%d/metrics" % server.server_port, timeout=3) as response:
                    body = response.read().decode()
                thread.join(4)
            self.assertIn("sweep_critical 1", body)
            self.assertIn("snapshot_valid 0", body)
            self.assertNotIn("lab-b", body)

    def test_missing_corrupt_future_stale(self):
        self.assertIn("sweep_fresh 0", self.body())
        self.op()
        self.assertIn("sweep_fresh 1", self.body(180))
        for delta in (-1, 181):
            self.assertNotIn("sweep_active", self.body(delta))
        (self.metrics / SWEEP_FILE).write_bytes(b"{}")
        self.assertIn("sweep_fresh 0", self.body())

    def test_interrupted_round_preserves_prior_until_expiry(self):
        self.op()
        previous = self.body()
        with patch.object(ops, "step", side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                self.op()
        self.assertEqual(previous, self.body())
        self.assertNotIn("sweep_critical", self.body(181))

    def test_sweep_reports_both_tenants_when_known(self):
        self.h.configure(self.login("lab-b-manager"), 0, 900, 128)
        directory = self.work / "lab-b"
        directory.mkdir(mode=0o700)
        step(self.factory(), "lab-b", directory, action="init", clock=self.clock)
        result = self.op()
        self.assertEqual((result["active"], result["critical"], result["unknown"]), (1, 0, 0))
        self.assertIn("sweep_target 1", self.body())
        self.assertIn("sweep_verified 1", self.body())

    def test_lock_and_unsafe_file(self):
        with private_dir(self.work) as fd:
            fcntl.flock(fd, fcntl.LOCK_EX)
            with self.assertRaises(BlockingIOError):
                self.op()
        (self.work / ops.BOOK).chmod(0o644)
        with self.assertRaises(ArchiveError):
            self.op()

    def test_clock_rollback_and_reinitialization(self):
        self.op()
        with self.assertRaises(ValueError):
            ops.initialize(self.work)
        self.now_ops -= 1
        with self.assertRaises(ArchiveError):
            self.op()

    def test_history_bounded(self):
        book = self.op("list")
        for i in range(70):
            ops.observe(book, "lab-a", "HOLD", i)
            ops.observe(book, "lab-a", "COMPLETE", i)
        self.assertEqual(len(book["events"]), ops.LIMIT)
        self.assertEqual(book["seq"], 70)

    def test_cli_reuses_existing_progress(self):
        import io
        from contextlib import redirect_stdout
        moved = self.root / "previous-a"
        self.a_dir.rename(moved)
        args = ["run", "--work", str(self.work), "--dir", str(self.root / "runtime"),
                "--metrics-dir", str(self.metrics), "--progress-a", str(moved),
                "--progress-b", str(self.root / "previous-b"), "--authorized-disposable-linux-vm"]
        with patch.object(ops, "open_sqlite", return_value=self.factory()), \
                redirect_stdout(io.StringIO()) as out:
            self.assertEqual(ops.main(args), 3)
        self.assertEqual(ops.strict_json(out.getvalue().strip().encode())["complete"], 1)
        self.assertFalse(self.a_dir.exists())
