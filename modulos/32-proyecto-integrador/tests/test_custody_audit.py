"""Comparación de extremo a extremo con SQLite y discos, metadatos S3 simulados."""
import io
import time
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from app import custody_audit as audit
from app.history import drain
from tests import test_custody_monitor as monitor
from tests import test_resilience as lifecycle


class AuditTest(unittest.TestCase):
    fixture = monitor.MonitorTest
    setUpClass = classmethod(fixture.setUpClass.__func__)
    tearDownClass = classmethod(fixture.tearDownClass.__func__)
    login, tick, fill, aged = fixture.login, fixture.tick, fixture.fill, fixture.aged
    factory = fixture.factory
    more = lifecycle.LifecycleTest.more

    def setUp(self):
        self.fixture.setUp(self)
        self.fixture.publish(self)
        self.folder = self.root / "receipts"
        self.folder.mkdir(mode=0o700)
        self.file = self.folder / "lab-a.receipt"
        self.ctx = (self.s, self.rep, self.key, self.t, self.folder)
        self.anchor = audit.capture(*self.ctx)

    def cli(self, anchor=None, tenant="lab-a"):
        args = ["check", "--dir", str(self.root), "--receipts", str(self.folder),
                "--tenant", tenant, "--authorized-disposable-linux-vm"]
        with patch.object(audit, "open_sqlite", return_value=self.ctx[:3]), \
                patch("sys.stdin", io.StringIO((anchor or self.anchor) + "\n")), \
                redirect_stdout(io.StringIO()) as out:
            code = audit.main(args)
        return code, out.getvalue().strip()

    def test_match_extension_and_exclusive_capture(self):
        original = self.file.read_bytes()
        self.assertEqual(self.file.stat().st_mode & 0o777, 0o600)
        self.a.until += 300
        self.assertEqual(self.cli(), (0, "CUSTODY_AUDIT_MATCH"))
        with self.assertRaises(FileExistsError):
            audit.capture(*self.ctx)
        self.assertEqual(original, self.file.read_bytes())

    def test_version_only_change_on_either_replica(self):
        for replica in (self.a, self.b):
            replica.version = "private-version"
            self.assertEqual(self.cli(), (1, "CUSTODY_AUDIT_HOLD"))
            replica.version = "v1"

    def test_shortened_retention_or_unavailable(self):
        self.b.until -= 1
        self.assertEqual(self.cli()[0], 1)
        self.b.until += 1
        self.a.off = True
        self.assertEqual(self.cli()[0], 1)

    def test_invalid_anchor_or_modified_bytes(self):
        self.assertEqual(self.cli("0" * 64)[0], 1)
        self.file.write_bytes(self.file.read_bytes() + b" ")
        self.assertEqual(self.cli()[0], 1)

    def test_wrong_tenant_and_insecure_file(self):
        self.file.rename(self.folder / "lab-b.receipt")
        self.assertEqual(self.cli(tenant="lab-b")[0], 1)
        self.file.symlink_to("lab-b.receipt")
        self.assertEqual(self.cli()[0], 1)
        self.file.unlink()
        (self.folder / "lab-b.receipt").rename(self.file)
        self.file.chmod(0o644)
        self.assertEqual(self.cli()[0], 1)

    def test_pending_and_new_batches_do_not_replace_reference(self):
        original = self.file.read_bytes()
        self.more()
        self.assertEqual(self.cli(), (2, "CUSTODY_AUDIT_REVIEW"))
        drain(self.s, self.t, self.rep, self.key)
        self.assertEqual(self.cli()[0], 2)
        self.assertEqual(original, self.file.read_bytes())

    def test_oldest_batch_outside_sample(self):
        for seq in range(2, 6):
            self.more(seq)
            drain(self.s, self.t, self.rep, self.key)
        self.file.unlink()
        self.anchor = audit.capture(*self.ctx)
        old = audit.parse(self.file.read_bytes(), self.anchor, self.s.keys["audit"])
        self.assertEqual(len(old["records"]), 5)
        first = old["records"][-1]["batch"]
        seen = []
        observe = self.a.observe

        def changed(t, bid):
            seen.append(bid)
            blob, meta = observe(t, bid)
            if bid == first:
                meta["version_id"] = "different"
            return blob, meta

        with patch.object(self.a, "observe", changed):
            sample = self.fixture.round(self)["tenants"][self.t]
            self.assertEqual((sample["state"], sample["scanned"]), ("OBSERVED", 4))
            self.assertNotIn(first, seen)
            self.assertEqual(self.cli()[0], 1)
            self.assertIn(first, seen)

    def test_exceed_report_limit(self):
        with patch("app.resilience.REPORT_CAP", 1):
            self.more()
            drain(self.s, self.t, self.rep, self.key)
            self.assertEqual(self.cli(), (1, "CUSTODY_AUDIT_HOLD"))

    def test_refuse_expiring_baseline(self):
        self.a.until = int(time.time()) + 300
        self.file.unlink()
        with self.assertRaisesRegex(ValueError, "BASELINE_NOT_READY"):
            audit.capture(*self.ctx)
        self.assertFalse(self.file.exists())
