"""Recorridos con SQLite y discos reales. Solo los metadatos S3 son simulados."""
import fcntl
import io
import json
import time
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from app import custody_sweep as sweep
from app.archive_tiers import ArchiveError
from app.history import drain
from app.log_reader import private_dir
from tests import test_custody_monitor as monitor
from tests import test_resilience as lifecycle


class SweepTest(unittest.TestCase):
    fixture = monitor.MonitorTest
    setUpClass = classmethod(fixture.setUpClass.__func__)
    tearDownClass = classmethod(fixture.tearDownClass.__func__)
    login, tick, fill, aged = fixture.login, fixture.tick, fixture.fill, fixture.aged
    factory = fixture.factory
    more = lifecycle.LifecycleTest.more

    def setUp(self):
        self.fixture.setUp(self)
        self.fixture.publish(self)
        self.progress = self.root / "progress"
        self.progress.mkdir(mode=0o700)
        self.file = self.progress / "lab-a.sweep.json"
        self.at = int(time.time())

    def add(self, seq):
        self.more(seq)
        drain(self.s, self.t, self.rep, self.key)

    def run_page(self, action="step", size=1, tenant="lab-a"):
        return sweep.step(self.factory(), tenant, self.progress, action=action, size=size,
                          clock=lambda: self.at)

    def test_restart_and_new_arrivals(self):
        self.add(2)
        self.assertEqual(self.run_page("init")["state"], "PARTIAL")
        self.add(3)
        r = self.run_page()
        self.assertEqual((r["verified"], r["target"], r["deferred"], r["state"]),
                         (2, 2, 1, "REVIEW"))
        r = self.run_page(size=3)
        self.assertEqual((r["cycle"], r["verified"], r["state"]), (2, 3, "COMPLETE"))
        self.assertEqual(self.file.stat().st_mode & 0o777, 0o600)

    def test_failure_does_not_starve_next_cycle(self):
        self.add(2)
        self.b.off = True
        self.assertEqual(self.run_page("init")["state"], "HOLD")
        self.b.off = False
        r = self.run_page()
        self.assertEqual((r["verified"], r["failed"], r["last_complete"]), (1, 1, None))
        self.add(3)
        r = self.run_page(size=3)
        self.assertEqual((r["target"], r["state"]), (3, "COMPLETE"))

    def test_drift_remains_blocked_until_original_returns(self):
        self.run_page("init")
        self.a.version = "replacement"
        for _ in range(2):
            self.assertEqual(self.run_page()["state"], "HOLD")
        self.a.version = "v1"
        self.b.until -= 10
        self.assertEqual(self.run_page()["state"], "HOLD")
        self.b.until += 30
        self.assertEqual(self.run_page()["state"], "COMPLETE")

    def test_prioritizes_shortest_retention_on_next_cycle(self):
        self.add(2)
        self.add(3)
        seen = []
        observe = self.a.observe

        def watch(t, bid):
            seen.append(bid)
            blob, meta = observe(t, bid)
            if len(seen) >= 3 and bid == seen[2]:
                meta["retain_until"] = self.at + 600
            return blob, meta

        with patch.object(self.a, "observe", watch):
            self.assertEqual(self.run_page("init", 3)["state"], "EXPIRING")
            self.run_page()
            self.assertEqual(seen[3], seen[2])
            self.assertEqual(len(set(seen[:3])), 3)

    def test_status_is_offline_and_detects_staleness(self):
        self.run_page("init")
        raw = self.file.read_bytes()
        self.at += 181
        with patch.object(self.a, "observe", side_effect=AssertionError):
            self.assertEqual(self.run_page("status")["state"], "STALE")
        self.assertEqual(self.file.read_bytes(), raw)
        self.at -= 200
        with self.assertRaises(ArchiveError):
            self.run_page()

    def test_late_cycle_and_next_fresh_pass(self):
        self.add(2)
        self.run_page("init")
        self.at += 3601
        self.assertEqual(self.run_page()["state"], "OVERDUE")
        self.assertEqual(self.run_page(size=2)["state"], "COMPLETE")

    def test_interrupted_replace_repeats_page(self):
        self.add(2)
        self.run_page("init")
        raw = self.file.read_bytes()
        with patch("app.agent_client.os.replace", side_effect=OSError):
            with self.assertRaises(OSError):
                self.run_page()
        self.assertEqual(self.file.read_bytes(), raw)
        self.assertEqual(self.run_page()["verified"], 2)

    def test_missing_tampered_or_wrong_scope(self):
        with self.assertRaises(ArchiveError):
            self.run_page()
        self.run_page("init")
        with self.assertRaises(ArchiveError):
            self.run_page("init")
        (self.progress / "lab-b.sweep.json").write_bytes(self.file.read_bytes())
        (self.progress / "lab-b.sweep.json").chmod(0o600)
        with self.assertRaises(ArchiveError):
            self.run_page(tenant="lab-b")
        envelope = json.loads(self.file.read_bytes())
        envelope["data"]["cycle"] += 1
        self.file.write_bytes(sweep.canonical(envelope))
        with self.assertRaises(ArchiveError):
            self.run_page()

    def test_insecure_file_and_lock(self):
        self.run_page("init")
        with private_dir(self.progress) as fd:
            fcntl.flock(fd, fcntl.LOCK_EX)
            with self.assertRaises(BlockingIOError):
                self.run_page()
        self.file.chmod(0o644)
        with self.assertRaises(ArchiveError):
            self.run_page()

    def test_manifest_change_blocks_without_overwrite(self):
        self.run_page("init")
        raw = self.file.read_bytes()
        with self.db.tx(True) as c:
            c.tenant(self.t, True)
            c.execute("UPDATE history_batch SET tag=? WHERE tenant=?", ("0"*64, self.t))
        with self.assertRaises(ArchiveError):
            self.run_page()
        self.assertEqual(self.file.read_bytes(), raw)

    def test_cli_aggregate_only(self):
        args = ["init", "--dir", str(self.root), "--progress", str(self.progress),
                "--tenant", self.t, "--authorized-disposable-linux-vm"]
        with patch.object(sweep, "open_sqlite", return_value=self.factory()), \
                redirect_stdout(io.StringIO()) as out:
            self.assertEqual(sweep.main(args), 0)
        self.assertEqual(json.loads(out.getvalue())["state"], "COMPLETE")
        self.assertNotIn(self.t, out.getvalue())
        self.assertNotIn(self.key, out.getvalue())

    def test_page_limits(self):
        for size in (0, 33, True):
            with self.assertRaises(ArchiveError):
                self.run_page("init", size)

    def test_crosses_legacy_receipt_cap(self):
        from app.siem_model import scenario
        for seq in range(2, 130):
            self.siem.ingest(self.asset["agent_token"], scenario(seq, self.now[0], "normal"))
            self.tick()
            self.now[0] += 901
            self.tick()
            drain(self.s, self.t, self.rep, self.key)
        r = self.run_page("init", 32)
        self.assertEqual(r["target"], 129)
        for expected in (64, 96, 128, 129):
            r = self.run_page(size=32)
            self.assertEqual(r["verified"], expected)
        self.assertEqual(r["state"], "COMPLETE")

    def test_empty_second_tenant_is_independent(self):
        self.h.configure(self.login("lab-b-manager"), 0, 900, 128)
        self.run_page("init")
        raw = self.file.read_bytes()
        r = self.run_page("init", tenant="lab-b")
        self.assertEqual((r["state"], r["verified"]), ("EMPTY", 0))
        self.assertEqual(self.file.read_bytes(), raw)

    def test_expiration_between_steps(self):
        self.a.until = self.at + 90
        self.assertEqual(self.run_page("init")["state"], "EXPIRING")
        self.at += 100
        self.assertEqual(self.run_page("status")["state"], "HOLD")

    def test_pending_work_never_returns_complete(self):
        self.more()
        page = self.run_page("init")
        self.assertGreater(page["pending"], 0)
        self.assertEqual(page["state"], "REVIEW")
