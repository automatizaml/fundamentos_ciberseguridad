"""Contratos locales de v1.8. Mocks PG explícitos, no sustituyen PostgreSQL nativo."""
import contextlib
import http.client
import json
import os
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from http.server import HTTPServer
from pathlib import Path
from unittest.mock import Mock,patch

from app import pg_siem_worker as pg
from app import siem_metrics as met
from app.crypto import new_keyring,write_private
from app.db import Database
from app.migrations import EXPECTED,EXPECTED_PG,assert_schema
from app.siem_scale_bench import measure,quantile
from app.siem_worker import serve

def counters(**kwargs):
    return {**dict.fromkeys(met.COUNTERS,0),**kwargs}

def info():
    return {"host":"127.0.0.1","port":"55432","dbname":"lab32","user":pg.LOGIN,"password":"x"*30}

class PgContracts(unittest.TestCase):
    def test_fixed_dsn(self):
        pg.validate_connection_settings(info())
        for bad in ({"host":"db"},{"host":"127.0.0.1,127.0.0.2"},{"port":"5432"},{"dbname":"other"},
                    {"user":"postgres"},{"user":"lab32_runtime"},{"password":"short"},{"options":"bad"},
                    {"hostaddr":"192.0.2.1"},{"service":"external"},{"sslmode":"allow"}):
            with self.subTest(bad_keys=list(bad)),self.assertRaises(ValueError):
                pg.validate_connection_settings({**info(),**bad})
    def test_only_audit_material(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);keys=new_keyring();source=root/"full.json";target=root/"audit.json"
            write_private(source,json.dumps(keys).encode())
            pg.prepare_audit(source,target)
            self.assertEqual(json.loads(target.read_text()),{"audit":keys["audit"]})
            self.assertEqual(target.stat().st_mode&0o777,0o600)
            self.assertEqual(pg.load_audit(target),keys["audit"])
            service=pg.WorkerService(Database(dsn="fixture-mock"),pg.load_audit(target))
            self.assertEqual(set(service.keys),{"audit"})
            with self.assertRaises(FileExistsError):pg.prepare_audit(source,target)
            with self.assertRaises(ValueError):pg.WorkerService(Database(sqlite_path=root/"mock"),keys["audit"])
    def test_invalid_audit_extra_and_permissions(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"key";write_private(p,json.dumps({"audit":"a"*64,"extra":1}).encode())
            with self.assertRaises(ValueError):pg.load_audit(p)
            p.write_text(json.dumps({"audit":"a"*64}));p.chmod(0o644)
            with self.assertRaises(Exception):pg.load_audit(p)
    def fake_role(self,**changes):
        c=Mock()
        good={"effective":pg.LOGIN,"login":pg.LOGIN,"worker":True,"rolsuper":False,"rolbypassrls":False,
              "rolcreaterole":False,"rolcreatedb":False,"rolreplication":False,"app":False,"owner":False,"seed":False,"extra":False}
        c.one.side_effect=[{**good,**changes},dict.fromkeys(("users","sessions","documents","tokens","enqueue"),False)]
        c.all.return_value=[{"version":v} for v in EXPECTED_PG]
        return c
    def test_role_positive_mock(self):pg.verify_role(self.fake_role())
    def test_role_rejections_mock(self):
        for k in ("rolsuper","rolbypassrls","rolcreaterole","rolcreatedb","rolreplication","app","owner","seed","extra"):
            with self.subTest(flag=k),self.assertRaises(ValueError):pg.verify_role(self.fake_role(**{k:True}))
        for bad in ({"effective":"postgres"},{"login":"postgres"},{"worker":False}):
            with self.assertRaises(ValueError):pg.verify_role(self.fake_role(**bad))
    def test_no_direct_privilege_mock(self):
        c=self.fake_role()
        good=c.one.side_effect.__next__()
        c.one.side_effect=[good,{"tokens":True}]
        with self.assertRaises(ValueError):pg.verify_role(c)
    def test_schema_split_mock(self):
        self.assertEqual(EXPECTED_PG,EXPECTED+(9,))
        for pg_backend,versions,success in ((False,EXPECTED,True),(True,EXPECTED_PG,True),(True,EXPECTED,False),(False,EXPECTED_PG,False)):
            c=Mock();c.pg=pg_backend;c.all.return_value=[{"version":v} for v in versions]
            if success:assert_schema(c)
            else:
                with self.assertRaises(ValueError):assert_schema(c)
    def test_worker_schema_v8_rejected_mock(self):
        c=self.fake_role();c.all.return_value=[{"version":v} for v in EXPECTED]
        with self.assertRaises(ValueError):pg.verify_role(c)
    def fake_db(self,c):
        s=Mock()
        @contextlib.contextmanager
        def tx(*_):yield c
        s.db.tx=tx
        return s
    def test_try_claim_busy_mock(self):
        c=Mock();c.one.side_effect=[{"id":"a"},{"acquired":False}]
        s=self.fake_db(c)
        with patch.object(pg,"verify_role"),patch.object(pg,"work_locked") as work:
            self.assertEqual(pg.step(s,"a"),{"state":"busy"})
            work.assert_not_called()
        c.tenant.assert_called_once_with("a")
        self.assertEqual(c.one.call_args.args[1],("tenant:a",))
    def test_try_claim_success_mock(self):
        c=Mock();c.one.side_effect=[{"id":"a"},{"acquired":True}];s=self.fake_db(c)
        with patch.object(pg,"verify_role"),patch.object(pg,"work_locked",return_value={"state":"ok"}) as work:
            self.assertEqual(pg.step(s,"a"),{"state":"ok"})
            self.assertEqual(work.call_args.args[:3],(s,c,"a"))
    def test_retry_classification_mock(self):
        class Busy(Exception):sqlstate="55P03"
        class Denied(Exception):sqlstate="42501"
        with patch.object(pg,"step",side_effect=Busy):self.assertEqual(pg.result_for(None,"a"),{"state":"busy"})
        with patch.object(pg,"step",side_effect=Denied),self.assertRaises(Denied):pg.result_for(None,"a")
    def test_parallel_dispatch_real_threads_mock_database(self):
        c=Mock();c.all.return_value=[{"id":"a"},{"id":"b"}];s=self.fake_db(c);barrier=threading.Barrier(2)
        threads=set()
        def run(_s,t):
            threads.add(threading.get_ident());barrier.wait(timeout=3)
            return {"state":"ok","index":{"events":2,"opened":1},"soc":{"opened":0}}
        with patch.object(pg,"verify_role"),patch.object(pg,"result_for",side_effect=run):
            result=pg.cycle(s,parallel=2)
        self.assertEqual(len(threads),2);self.assertEqual(result["events"],4);self.assertEqual(result["opened"],2)
    def test_cycle_cap_and_stop_mock(self):
        c=Mock();c.all.return_value=[{"id":str(i)} for i in range(101)];s=self.fake_db(c)
        with patch.object(pg,"verify_role"),self.assertRaises(ValueError):pg.cycle(s)
        c.all.return_value=[{"id":"a"}];stop=threading.Event();stop.set()
        with patch.object(pg,"verify_role"),patch.object(pg,"result_for") as f:
            self.assertEqual(pg.cycle(s,stop=stop)["ok"],0);f.assert_not_called()
        with self.assertRaises(ValueError):pg.cycle(s,parallel=9)

class Metrics(unittest.TestCase):
    def test_snapshot_fresh_stale_future_and_counter(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"metric";stamp=[100]
            s=met.Snapshot(p,lambda:stamp[0]);s.record(counters(ok=1,events=3))
            stamp[0]=101;s.record(counters(busy=2,events=4,opened=1))
            raw=met.render(p,now=101)
            self.assertIn('lab32_siem_worker_results_total{result="busy"} 2',raw)
            self.assertIn("lab32_siem_worker_events_total 7",raw)
            self.assertIn("lab32_siem_snapshot_fresh 1",raw)
            self.assertIn("lab32_siem_snapshot_fresh 0",met.render(p,now=132))
            self.assertIn("lab32_siem_snapshot_fresh 0",met.render(p,now=100))
            self.assertEqual(p.stat().st_mode&0o777,0o600)
    def test_absent_corrupt_and_unknown_fields(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"metric"
            self.assertIn("snapshot_valid 0",met.render(p,0))
            write_private(p,b'{"secret":"CANARY"}')
            self.assertIn("snapshot_valid 0",met.render(p,0));self.assertNotIn("CANARY",met.render(p,0))
            s=met.Snapshot(p,lambda:100)
            with self.assertRaises(ValueError):s.record(counters(events=-1))
            with self.assertRaises(ValueError):s.record(counters(events=True))
            with self.assertRaises(ValueError):s.record({"tenant":"private"})
    def test_exclusive_metrics_writer(self):
        with tempfile.TemporaryDirectory() as d:
            with met.Snapshot.open(d) as s:
                s.record(counters(ok=1))
                with self.assertRaises(BlockingIOError):
                    with met.Snapshot.open(d):pass
            with met.Snapshot.open(d) as new:
                new.record(counters(ok=1))
                self.assertEqual(met.load(Path(d)/met.FILE)["rounds"],1)
    def test_snapshot_permission_gate(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);p.chmod(0o755)
            with self.assertRaises(Exception):
                with met.Snapshot.open(p):pass
            p.chmod(0o700)
    def test_http_real_loopback_independent_staleness(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"metric";now=[100]
            met.Snapshot(p,lambda:100).record(counters(ok=1,events=6))
            with HTTPServer(("127.0.0.1",0),met.handler(p,lambda:now[0])) as server:
                th=threading.Thread(target=server.serve_forever);th.start()
                try:
                    conn=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
                    conn.request("GET","/metrics");r=conn.getresponse();self.assertEqual(r.status,200)
                    self.assertIn(b"snapshot_fresh 1",r.read())
                    now[0]=131;conn.request("GET","/metrics");self.assertIn(b"snapshot_fresh 0",conn.getresponse().read())
                    conn.request("GET","/other");r=conn.getresponse();self.assertEqual(r.status,404);r.read();conn.close()
                finally:server.shutdown();th.join(3)
    def test_sqlite_observer_records_every_round(self):
        stop=threading.Event()
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"metric";s=met.Snapshot(p,lambda:10)
            with patch("app.siem_worker.cycle",return_value=counters(not_due=2)):
                self.assertEqual(serve(None,stop,lambda _:None,rounds=2,poll=.1,observe=s.record),2)
            self.assertEqual(met.load(p)["totals"]["not_due"],4)

class Scale(unittest.TestCase):
    def test_small_real_scale(self):
        result=measure(3,9)
        self.assertEqual((result["rows"],result["pending"],result["rounds"]),(81,0,2))
    def test_bounds_and_percentiles(self):
        for args in ((0,1),(17,1),(1,129),(True,1)):
            with self.assertRaises(ValueError):measure(*args)
        self.assertEqual(quantile([1,2,3,100],.95),100)
        with self.assertRaises(ValueError):quantile([],.95)
