import unittest
from unittest.mock import MagicMock,patch
from pathlib import Path
from app.db_pool import reset_session,validate_size,DatabaseUnavailable
from app.performance import plan,local,summary
from app.staging import Stage,Hold
from app.api import create_app
from app.service import Service
from app.crypto import new_keyring

class PerformanceContracts(unittest.TestCase):
    def test_profiles_within_existing_quotas(self):
        self.assertEqual(plan("standard"),(12,48))
        for name in ("smoke","medium","standard"):
            a,w=plan(name);self.assertLessEqual(a*4,128);self.assertLessEqual(a*w*3,2000)
        with self.assertRaises(ValueError):plan("million")
    def test_summary(self):
        self.assertEqual(summary([1,2,3,4]),{"p50_ms":2.5,"p95_ms":4,"p99_ms":4,"max_ms":4})
    def test_real_sqlite_case(self):
        result=local("smoke")
        self.assertEqual(result["indexed_rows"],48)
        self.assertEqual(result["verified_rows"],48)
        self.assertEqual(result["replayed_batches"],4)
        self.assertEqual(result["pending"],0)
        self.assertFalse(result["sql_rls_checked"])
    def test_reset_discards_and_restores_settings(self):
        raw=MagicMock();reset_session(raw)
        self.assertEqual(raw.execute.call_args_list[0].args,("DISCARD ALL",))
        self.assertEqual(raw.execute.call_count,4)
        self.assertFalse(raw.autocommit)
    def test_reset_failure_does_not_leave_autocommit(self):
        raw=MagicMock();raw.execute.side_effect=RuntimeError()
        with self.assertRaises(RuntimeError):reset_session(raw)
        self.assertFalse(raw.autocommit)
    def test_pool_size_timeout_bounds(self):
        for x in (0,True,9,"4"):
            with self.assertRaises(ValueError):validate_size(x,2)
        for x in (0,True,6,float("nan")):
            with self.assertRaises(ValueError):validate_size(4,x)
        validate_size(4,.25)
    def test_failed_pool_maps_to_503(self):
        from fastapi.testclient import TestClient
        db=MagicMock();db.tx.side_effect=DatabaseUnavailable("private hidden")
        # Service constructor only stores DB and keyring.
        with TestClient(create_app(Service(db,new_keyring()))) as c:
            r=c.get("/ready",headers={"Host":"localhost"})
            self.assertEqual(r.status_code,503);self.assertEqual(r.json(),{"error":"database_unavailable"})
            self.assertEqual(r.headers["retry-after"],"2")
            self.assertEqual(c.get("/live",headers={"Host":"localhost"}).status_code,200)
    def test_perf_rejects_nonfresh_stage(self):
        obj=MagicMock(spec=Stage);obj.marker={"native":True,"restore":False}
        with self.assertRaises(Hold):Stage.performance(obj)
        obj.save.assert_not_called()
    def test_resilience_requires_smoke(self):
        obj=MagicMock(spec=Stage);obj.marker={"smoke":False}
        with self.assertRaises(Hold):Stage.resilience(obj)
        obj.run.assert_not_called()
    def test_alertmanager_no_delivery(self):
        import yaml
        d=yaml.safe_load((Path(__file__).resolve().parents[1]/"infra/observabilidad/alertmanager-lab.yml").read_text())
        self.assertEqual(d["receivers"],[{"name":"local-no-delivery"}])
        self.assertEqual(d["route"]["receiver"],"local-no-delivery")
