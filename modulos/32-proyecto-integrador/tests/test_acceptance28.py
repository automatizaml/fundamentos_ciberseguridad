"""Oráculos de aceptación y casos negativos de la v2.8 en laboratorio local."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from app import acceptance28 as bench
from app import custody_load as load
from app import custody_ops as ops


class AcceptanceTest(unittest.TestCase):
    def test_concurrent_archive_incident_and_restore(self):
        data = load.exercise(5)
        self.assertEqual(data["candidate"], "RESTORE_PENDING")
        self.assertEqual((data["restored_objects"], data["archived_rows"]), (10, 30))
        self.assertEqual([r["recovery_steps"] for r in data["drills"]], [3, 1])
        self.assertTrue(all(d["incident_resolved"] for d in data["drills"]))
        self.assertNotIn("lab-a", json.dumps(data))
        self.assertNotIn("agent_token", json.dumps(data))

    def test_explicit_authorization_and_bounds(self):
        for args in ([], ["--repeat", "2"], ["--case", "external"]):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                bench.main(args)
        for value in (True, 0, 257):
            with self.assertRaises(RuntimeError):
                load.exercise(value)

    def test_missing_child_is_not_zero_throughput(self):
        with patch.object(bench.subprocess, "run", return_value=Mock(returncode=1)):
            with self.assertRaisesRegex(RuntimeError, "CASE_SMOKE"):
                bench.suite(["smoke"], 1)

    def test_reject_cross_tenant_read(self):
        history = Mock()
        history.search.return_value = {"events": [{"asset": "foreign"}]}
        with self.assertRaisesRegex(RuntimeError, "CROSS_TENANT"):
            load.verify_rows(history, "token", "mine", "foreign", 1)

    def test_count_alone_cannot_hide_duplicate_row(self):
        history = Mock()
        event = dict(asset="mine", tier="archived", integrity="verified_local", event_no=2)
        history.search.side_effect = [{"events": []}, {"events": [event, event], "next_before": None}]
        with self.assertRaisesRegex(RuntimeError, "ROW_SEQUENCE"):
            load.verify_rows(history, "token", "mine", "foreign", 2)

    def test_reject_missing_replays_or_pending(self):
        sample = dict(profile="smoke", mode="sqlite", tenants=2, assets=4, batches=16,
                      verified_rows=48, indexed_rows=48, pending=0, replayed_batches=4)
        bench.check_ingest("smoke", sample)
        for change in ({"pending": 1}, {"replayed_batches": 3}, {"verified_rows": 47}):
            with self.assertRaisesRegex(RuntimeError, "INGEST_ACCEPTANCE"):
                bench.check_ingest("smoke", {**sample, **change})

    def test_reject_promotion_or_missing_restored_rows(self):
        with patch.object(load, "restore_bundle", return_value={"state": "ACTIVE"}):
            with self.assertRaisesRegex(RuntimeError, "RESTORE"):
                load.exercise(1)

    def test_summary_uses_median_not_fastest_run(self):
        samples = [dict.fromkeys(bench.FIELDS, v) for v in (12, 3, 4)]
        self.assertEqual(bench.aggregate(samples)["p95_ms"], dict(low=3, median=4, high=12))

    def test_invalid_page_limit_does_not_modify_book(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            ops.initialize(work)
            before = (work / ops.BOOK).read_bytes()
            for size in (0, 33, True):
                with self.assertRaisesRegex(ValueError, "OPS_SIZE"):
                    ops.operate(work, "run", size=size)
            self.assertEqual(before, (work / ops.BOOK).read_bytes())
