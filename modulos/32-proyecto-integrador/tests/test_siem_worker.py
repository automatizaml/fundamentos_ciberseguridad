"""Worker y salud v1.7: fixtures propios, SQLite real, concurrencia y procesos controlados."""
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

from app.agent_client import AgentError
from app.agent_logs import loop,run
from app.assets import Assets
from app.backup import backup,ledger_export,restore_candidate
from app.config import Policy
from app.crypto import new_keyring,write_private,canonical
from app.db import Database,init_sqlite
from app.migrations import migrate_sqlite
from app.service import Service,seed,Rechazo
from app.siem import Siem
from app.siem_model import BatchV2,SourceReport,WireEvent,scenario,parse_batch
from app.siem_worker import step,cycle,serve,backoff
from tests.test_mfa import Clock
from tests.test_log_collection import append,nginx,application,journal,postgres,docker,NOW,CANARY,TOKEN
import httpx

def make_batch(seq,now,*,state="drained",count=5,invalid=0,remaining=0):
    events=[WireEvent(source="application",code="application_auth_failure",count=1,observed_at=now) for _ in range(count)]
    if invalid:events.append(WireEvent(source="collector",code="collector_gap",count=min(100,invalid),observed_at=now))
    events.append(WireEvent(source="collector",code="collector_checkpoint",count=1,observed_at=now))
    return BatchV2(schema_version=2,sequence=seq,mode="local_vm",events=events,
      reports=[SourceReport(source="application",state=state,seen=count+invalid,ignored=0,invalid=invalid,remaining_bytes=remaining,rotations=0)])

class Protocol(unittest.TestCase):
    def test_legacy_exact_serialization(self):
        old=scenario(1,NOW);p=old.model_dump()
        self.assertEqual(parse_batch(p).model_dump(),p);self.assertNotIn("reports",p)
    def test_accounting_and_closed(self):
        d=make_batch(1,NOW).model_dump()
        for mutate in (
            lambda p:p["reports"][0].update(seen=4),
            lambda p:p["reports"][0].update(remaining_bytes=1),
            lambda p:p["reports"][0].update(path=CANARY),
            lambda p:p["reports"].append(p["reports"][0]),
            lambda p:p["reports"][0].update(source="nginx"),
            lambda p:p.update(mode="synthetic"),
            lambda p:p["events"].pop(),
            lambda p:p["reports"][0].update(state="not_sampled",remaining_bytes=None),
        ):
            p=json.loads(json.dumps(d));mutate(p)
            with self.assertRaises(ValueError):parse_batch(p)
    def test_gap_validation(self):
        p=make_batch(1,NOW,invalid=2).model_dump();p["events"][-2]["count"]=1
        with self.assertRaises(ValueError):parse_batch(p)
    def test_max_wire_size(self):
        events=[WireEvent(source="nginx",code="nginx_http_5xx",count=1,observed_at=4102444800) for _ in range(14)]
        events.extend([WireEvent(source="collector",code="collector_gap",count=100,observed_at=4102444800),WireEvent(source="collector",code="collector_checkpoint",count=1,observed_at=4102444800)])
        reports=[SourceReport(source="nginx",state="backlog",seen=128,ignored=0,invalid=114,remaining_bytes=2000000000,rotations=1)]
        reports.extend(SourceReport(source=x,state="backlog",seen=128,ignored=0,invalid=128,remaining_bytes=2000000000,rotations=1) for x in ("application","linux","postgres","docker"))
        body=BatchV2(schema_version=2,sequence=2000000000,mode="local_vm",events=events,reports=reports)
        self.assertLessEqual(len(body.model_dump_json().encode()),4096)
    def test_reports_partial_backlog_not_sampled(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);src=root/"src";src.mkdir(mode=0o700);st=root/"st";st.mkdir(mode=0o700)
            append(src/"nginx.jsonl",nginx()*15)
            append(src/"application.jsonl",application()[:-1])
            sent=[]
            def ack(req):
                sent.append(json.loads(req.content));return httpx.Response(200,json={"sequence":len(sent),"duplicate":False,"received":NOW})
            with httpx.Client(base_url="https://127.0.0.1:9443",transport=httpx.MockTransport(ack)) as c:
                run(c,TOKEN,st,src,("nginx.jsonl","application.jsonl"),lambda:NOW)
                run(c,TOKEN,st,src,("nginx.jsonl","application.jsonl"),lambda:NOW)
            a={x["source"]:x for x in sent[0]["reports"]};b={x["source"]:x for x in sent[1]["reports"]}
            self.assertEqual(a["nginx"]["state"],"backlog");self.assertEqual(a["application"]["state"],"not_sampled")
            self.assertEqual(b["application"]["state"],"partial");self.assertEqual(b["nginx"]["state"],"drained")
            self.assertNotIn(CANARY,json.dumps(sent))
    def test_pending_v1_replays_exact_bytes(self):
        # Simulate a v1.6 outbox persisted before upgrade. It has no reports.
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);src=root/"src";src.mkdir(mode=0o700);st=root/"st";st.mkdir(mode=0o700)
            append(src/"nginx.jsonl",nginx())
            sent=[]
            def lose(req):sent.append(json.loads(req.content));raise httpx.ReadTimeout("fixture")
            with httpx.Client(base_url="https://127.0.0.1:9443",transport=httpx.MockTransport(lose)) as c:
                with self.assertRaises(AgentError):run(c,TOKEN,st,src,("nginx.jsonl",),lambda:NOW)
            state_path=st/"local-logs.json";state=json.loads(state_path.read_text());p=state["pending"]["body"]
            p["schema_version"]=1;p.pop("reports");state_path.write_text(json.dumps(state))
            expected=json.dumps(p,sort_keys=True,separators=(",",":")).encode()
            def ack(req):
                self.assertEqual(req.content,expected);return httpx.Response(200,json={"sequence":1,"duplicate":True,"received":NOW})
            with httpx.Client(base_url="https://127.0.0.1:9443",transport=httpx.MockTransport(ack)) as c:
                run(c,TOKEN,st,src,("nginx.jsonl",),lambda:NOW)
            self.assertEqual(json.loads(state_path.read_text())["last_ack"],1)

class FakeStop:
    def __init__(self,n):self.limit=n;self.sleeps=[]
    def is_set(self):return len(self.sleeps)>=self.limit
    def wait(self,delay):self.sleeps.append(delay);return self.is_set()

class AgentLoop(unittest.TestCase):
    def test_retry_backoff_and_reset(self):
        stop=FakeStop(4);out=[];attempts=iter([AgentError("HTTP_429"),AgentError("TRANSPORT_FAILURE"),{"sequence":1},AgentError("HTTP_503")])
        def send():
            a=next(attempts)
            if isinstance(a,Exception):raise a
            return a
        loop(send,stop,out.append,continuous=True,jitter=lambda *_:0)
        self.assertEqual(stop.sleeps,[5.5,11,5.5,5.5]);self.assertEqual(out[2],{"sequence":1})
    def test_terminal_error_does_not_retry(self):
        stop=FakeStop(3)
        def send():raise AgentError("SOURCE_REPLACED_OR_TRUNCATED")
        with self.assertRaisesRegex(AgentError,"SOURCE_REPLACED_OR_TRUNCATED"):loop(send,stop,lambda _:None,continuous=True)
        self.assertEqual(stop.sleeps,[])
    def test_backoff_cap(self):
        stop=FakeStop(10)
        def send():raise AgentError("HTTP_429")
        loop(send,stop,lambda _:None,continuous=True,jitter=lambda *_:1)
        self.assertEqual(max(stop.sleeps),60);self.assertEqual(backoff(100),120)

class Worker(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory();cls.base=Path(cls.tmp.name)/"base.db"
        init_sqlite(cls.base);cls.users=seed(Database(sqlite_path=cls.base))
    @classmethod
    def tearDownClass(cls):cls.tmp.cleanup()
    def setUp(self):
        self.tmp2=tempfile.TemporaryDirectory();self.root=Path(self.tmp2.name);self.path=self.root/"lab.db"
        with closing(sqlite3.connect(self.base)) as src,closing(sqlite3.connect(self.path)) as dst:src.backup(dst)
        self.path.chmod(0o600);self.db=Database(sqlite_path=self.path);self.clock=Clock()
        self.keys=new_keyring();self.s=Service(self.db,self.keys,clock=self.clock,policy=Policy(session_seconds=1800))
        self.siem=Siem(self.s)
        self.managers={}
        for t in ("lab-a","lab-b"):
            u=next(x for x in self.users if x["login"]==t+"-manager")
            self.managers[t]=self.s.login(u["login"],u["password"])["access_token"]
        self.asset=Assets(self.s).create(self.managers["lab-a"],"fixture-local-agent")
    def tearDown(self):self.tmp2.cleanup()
    def send(self,seq=1,**kw):
        return self.siem.ingest(self.asset["agent_token"],make_batch(seq,self.clock(),**kw))
    def overview(self,t="lab-a"):return self.siem.overview(self.managers[t])
    def test_schedule_and_tenant_isolation(self):
        self.send()
        self.assertEqual(self.overview()["collectors"][0]["state"],"pending")
        a=cycle(self.s);self.assertEqual((a["ok"],a["events"],a["opened"]),(2,6,1))
        self.assertEqual(cycle(self.s)["not_due"],2)
        h=self.overview();self.assertEqual(h["worker"]["state"],"recent");self.assertEqual(h["worker"]["cycles"],1)
        self.assertEqual(h["collectors"][0]["state"],"declared_drained")
        self.assertFalse(h["collectors"][0]["coverage_certified"])
        self.assertEqual(self.overview("lab-b")["collectors"],[])
        self.clock.advance(10);self.assertEqual(cycle(self.s)["ok"],2)
    def test_atomic_savepoint_and_failure_isolation(self):
        self.send()
        from app.siem_worker import sweep_tenant
        def fail(s,c,t):
            if t=="lab-a":raise RuntimeError(CANARY)
            return sweep_tenant(s,c,t)
        with patch("app.siem_worker.sweep_tenant",side_effect=fail):
            a=cycle(self.s);self.assertEqual((a["ok"],a["failed"]),(1,1))
        h=self.overview();self.assertEqual(h["retained"],0);self.assertEqual(h["queue"]["pending"]["n"],1)
        self.assertEqual(h["worker"]["state"],"backoff");self.assertNotIn(CANARY,json.dumps(h))
        self.assertEqual(h["collectors"][0]["sources"],[])
        self.assertEqual(step(self.s,"lab-a")["state"],"not_due")
        self.clock.advance(5);self.assertEqual(step(self.s,"lab-a")["state"],"ok")
        self.assertEqual(self.overview()["worker"]["failure_streak"],0)
        self.assertEqual(self.overview()["retained"],6)
    def test_concurrent_claim_one_due_cycle(self):
        self.send()
        with ThreadPoolExecutor(max_workers=4) as pool:
            results=list(pool.map(lambda _:step(self.s,"lab-a"),range(4)))
        self.assertEqual(sorted(x["state"] for x in results),["not_due","not_due","not_due","ok"])
        self.assertEqual(self.overview()["retained"],6);self.assertEqual(self.overview()["worker"]["cycles"],1)
    def test_backlog_drain_and_fairness(self):
        for seq in range(1,11):
            self.send(seq,count=1);self.clock.advance(5)
        r=cycle(self.s);self.assertEqual((r["ok"],r["events"]),(2,16))
        self.assertEqual(self.overview()["queue"]["pending"]["n"],2)
        self.assertEqual(self.overview()["worker"]["next_due"],self.clock()+2)
        self.clock.advance(2);r=cycle(self.s);self.assertEqual((r["ok"],r["not_due"],r["events"]),(1,1,4))
        self.assertEqual(self.overview()["retained"],20)
    def test_health_stale_not_clear(self):
        self.send();cycle(self.s)
        self.clock.advance(301);cycle(self.s)
        with self.db.tx() as c:self.assertEqual(c.one("SELECT signal FROM soc_incidents WHERE rule='siem_auth_burst'")["signal"],"unknown")
        self.assertEqual(self.overview()["collectors"][0]["state"],"stale")
        self.clock.advance(60);self.assertEqual(self.overview()["worker"]["state"],"stale")
    def test_degraded_and_report_tamper(self):
        self.send(state="backlog",remaining=10,invalid=1);cycle(self.s)
        h=self.overview()["collectors"][0];self.assertEqual(h["state"],"degraded")
        self.assertEqual(h["sources"][0]["remaining_bytes"],10)
        with self.db.tx(True) as c:c.execute("UPDATE siem_collector_report SET payload='[]'")
        with self.assertRaises(Rechazo) as caught:self.overview()
        self.assertEqual(caught.exception.code,"siem_integrity")
    def test_delayed_report_not_fresh(self):
        late=make_batch(1,self.clock()-3600,count=0)
        self.siem.ingest(self.asset["agent_token"],late);cycle(self.s)
        h=self.overview()["collectors"][0]
        self.assertEqual(h["state"],"unreported");self.assertEqual(h["report_age_seconds"],3600)
    def test_v1_after_v2_report_not_current(self):
        self.send();cycle(self.s);self.clock.advance(10)
        p=make_batch(2,self.clock(),count=0).model_dump();p.pop("reports");p["schema_version"]=1
        self.siem.ingest(self.asset["agent_token"],parse_batch(p));cycle(self.s)
        self.assertEqual(self.overview()["collectors"][0]["state"],"unreported")
    def test_quarantine_refuses_worker_and_clears_health(self):
        self.send();cycle(self.s)
        arc=self.root/"backup.enc";ledger=self.root/"ledger.json";candidate=self.root/"candidate.db"
        backup(self.db,self.keys,arc);restore_candidate(arc,candidate,ledger_export(self.db,self.keys),self.keys)
        restored=Service(Database(sqlite_path=candidate),self.keys,clock=self.clock)
        with self.assertRaises(Rechazo):cycle(restored)
        with restored.db.tx() as c:
            self.assertEqual(c.one("SELECT count(*) n FROM siem_runtime")["n"],0)
            self.assertEqual(c.one("SELECT count(*) n FROM siem_collector_report")["n"],0)
            self.assertEqual(c.one("SELECT count(*) n FROM siem_events")["n"],6)
    def test_clock_regression(self):
        self.send();cycle(self.s)
        self.clock.advance(-20);self.assertEqual(step(self.s,"lab-a")["state"],"clock")
        with self.db.tx() as c:
            from app.siem_health import worker_health
            self.assertEqual(worker_health(c,"lab-a",self.clock())["state"],"clock")
    def test_v7_migration_preserves_queue_and_legacy_replay(self):
        legacy=scenario(1,self.clock())
        synthetic=Assets(self.s).create(self.managers["lab-a"],"sim fixture")
        self.siem.ingest(synthetic["agent_token"],legacy)
        with self.db.tx(True) as c:
            c.execute("DROP TABLE siem_collector_report");c.execute("DROP TABLE siem_runtime");c.execute("DELETE FROM schema_migrations WHERE version=8")
        self.assertEqual(migrate_sqlite(self.path),{"version":8,"changed":True})
        self.assertTrue(self.siem.ingest(synthetic["agent_token"],legacy)["duplicate"])
        self.assertEqual(cycle(self.s)["events"],3)
    def test_process_crash_during_transaction_replays_once(self):
        self.clock.stamp=int(time.time());self.send()
        write_private(self.root/"keys.json",canonical(self.keys))
        script="""import os,sys
from pathlib import Path
from unittest.mock import patch
from app.crypto import load_keyring
from app.service import Service
from app.db import Database
from app.siem_worker import step
root=Path(sys.argv[1])
s=Service(Database(sqlite_path=root/'lab.db'),load_keyring(root/'keys.json'))
with patch('app.siem_worker.sweep_tenant',side_effect=lambda *_:os._exit(42)):
    step(s,'lab-a')
"""
        out=subprocess.run([sys.executable,"-c",script,str(self.root)],capture_output=True,timeout=8)
        self.assertEqual(out.returncode,42)
        with self.db.tx() as c:
            self.assertEqual(c.one("SELECT count(*) n FROM siem_events")["n"],0)
            self.assertEqual(c.one("SELECT count(*) n FROM siem_queue")["n"],1)
            self.assertEqual(c.one("SELECT count(*) n FROM siem_runtime")["n"],0)
        self.assertEqual(step(self.s,"lab-a")["state"],"ok")
        self.assertEqual(self.overview()["retained"],6)
        self.assertEqual(step(self.s,"lab-a")["state"],"not_due")
    def test_integrity_failure_backoff(self):
        self.send();cycle(self.s);self.clock.advance(10);self.send(2)
        with self.db.tx(True) as c:c.execute("UPDATE siem_events SET count=2 WHERE event_no=1")
        self.assertEqual(step(self.s,"lab-a"),{"state":"failed","error":"integrity"})
        with self.db.tx() as c:
            self.assertEqual(c.one("SELECT count(*) n FROM siem_events")["n"],6)
            self.assertEqual(c.one("SELECT count(*) n FROM siem_queue")["n"],1)
            self.assertEqual(c.one("SELECT last_error FROM siem_runtime WHERE tenant='lab-a'")["last_error"],"integrity")
    def test_subprocess_continuous_and_sigterm(self):
        if os.getuid()==0:self.skipTest("requires non-root")
        self.clock.stamp=int(time.time());self.send()
        # Real process against only this private temporary SQLite DB.
        write_private(self.root/"keys.json",canonical(self.keys))
        cmd=[sys.executable,"-m","app.siem_worker","--dir",str(self.root),"--authorized-isolated-linux-vm","--continuous"]
        proc=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        try:
            deadline=time.monotonic()+8
            while time.monotonic()<deadline:
                with self.db.tx() as c:
                    n=c.one("SELECT count(*) n FROM siem_runtime WHERE tenant='lab-a' AND cycles>0")["n"]
                if n:break
                if proc.poll() is not None:self.fail("worker exited early")
                time.sleep(.05)
            self.assertTrue(n)
            proc.terminate();out,err=proc.communicate(timeout=6)
            self.assertEqual(proc.returncode,0);self.assertNotIn(CANARY,out+err)
            self.assertTrue(json.loads(out.splitlines()[0])["ok"]>0)
        finally:
            if proc.poll() is None:proc.kill();proc.communicate(timeout=3)
