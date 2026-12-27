"""SIEM: fixtures originales, API, transacciones reales SQLite, cola y correlación."""
import asyncio
import json
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch
import httpx
from app.api import create_app
from app.agent_client import run_once,load_state,AgentError
from app.assets import Assets
from app.backup import backup,ledger_export,restore_candidate
from app.config import Policy
from app.crypto import new_keyring
from app.db import Database,init_sqlite
from app.migrations import migrate_sqlite,assert_schema
from app.service import Service,seed
from app.siem import Siem,export_tenant,verify_archive
from app.siem_model import Batch,WireEvent,normalize,parse_fixture,scenario,correlate
from tests.test_mfa import Clock,ORIGIN,H

class Models(unittest.TestCase):
    def test_fixture_and_catalog(self):
        a=parse_fixture("LAB32|1800000000|nginx|nginx_http_5xx|7")
        self.assertEqual(normalize(a),{"source":"nginx","code":"nginx_http_5xx","category":"availability","severity":"warning","observed":1800000000,"count":7})
        for line in ("random log","LAB32|1800000000|linux|nginx_http_5xx|7","LAB32|1800000000|collector|collector_checkpoint|2","LAB32|1800000000|nginx|nginx_http_5xx|101","LAB32|1|nginx|nginx_http_5xx|1|secret"):
            with self.assertRaises(ValueError):parse_fixture(line)
        self.assertEqual(len(scenario(1,1800000000,"auth_burst").events),4)
    def test_closed_schema(self):
        d=scenario(1,1800000000).model_dump()
        for changes in ({"mode":"invalid"},{"sequence":True},{"events":[]},{"events":d["events"]*6},{"raw":"fixture"}):
            with self.assertRaises(ValueError):Batch.model_validate({**d,**changes})
        for changes in ({"source":"postgres"},{"severity":"critical"},{"observed_at":"1"},{"count":True},{"message":"secret"}):
            with self.assertRaises(ValueError):WireEvent.model_validate({**d["events"][0],**changes})
    def test_window_and_coverage(self):
        now=1800000000
        a={"event_no":1,"source":"linux","code":"linux_auth_failure","count":12,"received":now-120,"observed":now-120}
        self.assertEqual(correlate([a],now,True)["siem_auth_burst"]["severity"],"critical")
        self.assertEqual(correlate([a],now+1,False)["siem_auth_burst"]["signal"],"unknown")
        self.assertEqual(correlate([a],now+1,True)["siem_auth_burst"]["signal"],"clear")
        self.assertEqual(correlate([a],now,True,False)["siem_auth_burst"]["signal"],"inactive")
        b={**a,"event_no":2,"source":"application","code":"application_auth_failure","count":1}
        self.assertEqual(correlate([a,b],now,False)["siem_multi_source_auth"]["signal"],"present")

class SiemContract(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory();cls.base=Path(cls.tmp.name)/"base.db"
        init_sqlite(cls.base);cls.records={r["login"]:r for r in seed(Database(sqlite_path=cls.base))}
    @classmethod
    def tearDownClass(cls):cls.tmp.cleanup()
    async def asyncSetUp(self):
        self.root=tempfile.TemporaryDirectory();self.path=Path(self.root.name)/"db"
        with closing(sqlite3.connect(self.base)) as src,closing(sqlite3.connect(self.path)) as dst:src.backup(dst)
        self.db=Database(sqlite_path=self.path);self.clock=Clock();self.keys=new_keyring()
        self.s=Service(self.db,self.keys,clock=self.clock,policy=Policy(session_seconds=1800))
        self.app=create_app(self.s);self.clients=[];self.manager=await self.login("lab-a-manager")
        r=await self.manager.post("/ui/api/assets",json={"label":"vm-siem-fixture"});self.assertEqual(r.status_code,201);self.asset=r.json()
    async def asyncTearDown(self):
        for c in self.clients:await c.aclose()
        self.root.cleanup()
    def client(self,headers=None):
        c=httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app,raise_app_exceptions=False),base_url=ORIGIN,headers=headers or {})
        self.clients.append(c);return c
    async def login(self,name):
        c=self.client(H);r=await c.post("/ui/api/login",json={"login":name,"password":self.records[name]["password"]})
        self.assertEqual(r.status_code,200);return c
    def body(self,seq=1,name="auth_burst"):return scenario(seq,self.clock(),name).model_dump()
    async def send(self,seq=1,name="auth_burst",body=None,token=None,headers=None):
        c=self.client({"Authorization":"Agent "+(token or self.asset["agent_token"]),**(headers or {})})
        return await c.post("/agent/v1/events",json=self.body(seq,name) if body is None else body)
    async def tick(self,c=None):
        r=await (c or self.manager).post("/ui/api/siem/process",json={});self.assertEqual(r.status_code,200,r.text);return r.json()
    async def overview(self,c=None):
        r=await (c or self.manager).get("/ui/api/siem");self.assertEqual(r.status_code,200,r.text);return r.json()
    async def search(self,query="",c=None):
        r=await (c or self.manager).get("/ui/api/siem/events"+query);self.assertEqual(r.status_code,200,r.text);return r.json()
    async def cases(self):
        r=await self.manager.get("/ui/api/soc");self.assertEqual(r.status_code,200,r.text);return r.json()["cases"]
    async def case(self,rule="siem_auth_burst"):
        return next(x for x in await self.cases() if x["rule"]==rule and x["workflow"]!="resolved")
    async def transition(self,x,state,confirm=False):
        return await self.manager.post("/ui/api/soc/"+x["id"]+"/transition",json={"expected_revision":x["revision"],"workflow":state,"confirm":confirm})
    async def test_queue_ack_and_idempotent_index(self):
        d=self.body();r=await self.send(body=d);self.assertEqual(r.status_code,200,r.text)
        self.assertFalse(r.json()["duplicate"]);self.assertEqual((await self.search())["events"],[])
        self.assertEqual((await self.overview())["queue"]["pending"]["n"],1)
        self.assertTrue((await self.send(body=d)).json()["duplicate"])
        out=await self.tick();self.assertEqual((out["batches"],out["events"],out["opened"]),(1,4,2))
        self.assertEqual(len((await self.search())["events"]),4)
        self.assertTrue((await self.send(body=d)).json()["duplicate"])
        self.assertEqual((await self.tick())["events"],0)
        self.assertEqual((await self.case())["occurrences"],1)
        ov=await self.overview();self.assertEqual(ov["stats"]["processed_events"],4)
        self.assertNotIn(self.asset["agent_token"],json.dumps(ov))
    async def test_sequence_rate_clock_conflict(self):
        self.assertEqual((await self.send(2)).status_code,409)
        body=self.body();self.assertEqual((await self.send(body=body)).status_code,200)
        self.assertEqual((await self.send(1,"normal")).status_code,409)
        self.assertEqual((await self.send(2)).status_code,429)
        self.clock.advance(5)
        old=self.body(2);old["events"][0]["observed_at"]-=301
        self.assertEqual((await self.send(body=old)).status_code,422)
        self.assertEqual((await self.send(2)).status_code,200)
    async def test_input_and_auth_boundary(self):
        self.assertEqual((await self.send(token="lab32a_"+"A"*43)).status_code,401)
        for headers in ({"Origin":ORIGIN},{"Cookie":"x=y"},{"Authorization":"Bearer "+self.asset["agent_token"]}):
            self.assertEqual((await self.send(headers=headers)).status_code,401)
        self.assertEqual((await self.send(body={**self.body(),"tenant":"lab-b"})).status_code,422)
        bad=self.body();bad["events"][0]["raw"]="ficticio"
        self.assertEqual((await self.send(body=bad)).status_code,422)
        self.assertEqual((await self.send(body={"x":"a"*5000})).status_code,413)
        c=self.client({"Authorization":"Agent "+self.asset["agent_token"],"X-Lab32-Request":"1"})
        self.assertEqual((await c.get("/ui/api/siem")).status_code,401)
    async def test_separate_heartbeat_sequence(self):
        from app.agent_collect import synthetic
        c=self.client({"Authorization":"Agent "+self.asset["agent_token"]})
        self.assertEqual((await c.post("/agent/v1/heartbeat",json=synthetic(1,self.clock()).model_dump())).status_code,200)
        self.assertEqual((await self.send(1)).status_code,200)
    async def test_isolation_and_scope(self):
        await self.send();await self.tick()
        editor=await self.login("lab-a-editor");reader=await self.login("lab-a-reader");other=await self.login("lab-b-manager")
        for c in (editor,reader):
            self.assertEqual((await c.get("/ui/api/siem/events")).status_code,403)
            self.assertEqual((await c.post("/ui/api/siem/process",json={})).status_code,403)
        self.assertEqual((await self.search(c=other))["events"],[])
        self.assertEqual((await other.get("/ui/api/siem/events/1")).status_code,404)
        self.assertEqual((await self.overview(other))["cases"],0)
        self.assertEqual((await self.manager.post("/ui/api/siem/process",headers={"Origin":"https://foreign.test"},json={})).status_code,403)
    async def test_search_filters_cursor_and_detail(self):
        await self.send();await self.tick()
        d=await self.search("?limit=2");self.assertEqual([v["event_no"] for v in d["events"]],[4,3]);self.assertEqual(d["next_before"],3)
        d=await self.search("?limit=2&before=3");self.assertEqual([v["event_no"] for v in d["events"]],[2,1]);self.assertIsNone(d["next_before"])
        d=await self.search("?source=linux&code=linux_auth_failure&asset="+self.asset["id"])
        self.assertEqual(len(d["events"]),1);self.assertEqual(d["events"][0]["count"],4)
        no=d["events"][0]["event_no"];r=await self.manager.get(f"/ui/api/siem/events/{no}");self.assertEqual(r.status_code,200)
        self.assertEqual(r.json()["integrity"],"verified_local");self.assertEqual(len(r.json()["sha256"]),64)
        self.assertNotIn("tag",r.json()["event"])
        self.assertEqual((await self.manager.get("/ui/api/siem/events?limit=101")).status_code,422)
        self.assertEqual((await self.manager.get("/ui/api/siem/events?source=not_valid")).status_code,422)
    async def test_soc_integration_escalation_metrics_and_clear(self):
        await self.send();self.clock.advance(2);await self.tick()
        x=await self.case();self.assertEqual(x["peak"],"warning")
        d=(await self.manager.get("/ui/api/soc/"+x["id"])).json()
        self.assertEqual(d["case"]["first_evidence"]["source"],"siem");self.assertEqual(d["case"]["first_evidence"]["value"],9)
        self.clock.advance(5);await self.send(2);await self.tick()
        y=await self.case();self.assertEqual(y["id"],x["id"]);self.assertEqual(y["peak"],"critical");self.assertEqual(y["occurrences"],2)
        self.clock.advance(3);self.assertEqual((await self.transition(y,"acknowledged")).status_code,200);y=await self.case()
        self.assertEqual((await self.transition(y,"investigating")).status_code,200);y=await self.case()
        self.assertEqual((await self.transition(y,"resolved",True)).status_code,409)
        self.clock.advance(301);await self.tick()
        self.assertEqual((await self.case())["signal"],"unknown")
        self.assertEqual((await self.send(3,"checkpoint")).status_code,200)
        await self.tick();y=await self.case();self.assertEqual(y["signal"],"clear")
        self.assertEqual((await self.transition(y,"resolved",True)).status_code,200)
        ov=await self.overview();self.assertGreaterEqual(ov["metrics"]["receipt_to_case"]["n"],2)
        self.assertEqual(ov["metrics"]["ack"]["n"],1);self.assertEqual(ov["metrics"]["resolution"]["n"],1)
        self.clock.advance(5);await self.send(4);await self.tick()
        self.assertNotEqual((await self.case())["id"],x["id"])
    async def test_backlog_prevents_clear(self):
        await self.send();await self.tick()
        self.clock.advance(301);await self.send(2,"checkpoint")
        self.assertEqual((await self.case())["signal"],"present") # snapshot, no evaluation yet
        # Direct closure always re-checks current coverage; no fresh processed checkpoint.
        x=await self.case();await self.transition(x,"acknowledged");x=await self.case();await self.transition(x,"investigating");x=await self.case()
        self.assertEqual((await self.transition(x,"resolved",True)).status_code,409)
        await self.tick();self.assertEqual((await self.case())["signal"],"clear")
    async def test_change_service_and_http(self):
        await self.send(1,"change_service");self.clock.advance(5);await self.send(2,"http_errors");await self.tick()
        self.assertEqual({x["rule"] for x in await self.cases()},{"siem_change_service","siem_http_errors"})
    async def test_queue_capacity_and_worker_bound(self):
        with patch("app.siem.QUEUE_LIMIT",1):
            await self.send();self.clock.advance(5)
            self.assertEqual((await self.send(2)).json()["error"],"siem_queue_full")
            await self.tick();self.assertEqual((await self.send(2)).status_code,200)
        for n in range(3,12):
            self.clock.advance(5);self.assertEqual((await self.send(n,"normal")).status_code,200)
        report=await self.tick();self.assertEqual(report["batches"],8)
        self.assertEqual((await self.overview())["queue"]["pending"]["n"],2)
        self.assertEqual((await self.tick())["batches"],2)
    async def test_tampered_batch_held_and_event_tamper(self):
        await self.send()
        with self.db.tx(True) as c:c.execute("UPDATE siem_queue SET payload='{}'")
        self.assertEqual((await self.tick())["held"],1)
        self.assertEqual((await self.overview())["queue"]["held"]["n"],1)
        self.assertEqual((await self.search())["events"],[])
        self.clock.advance(5);await self.send(2,"normal");await self.tick()
        self.assertEqual(len((await self.search())["events"]),3)
        with self.db.tx(True) as c:c.execute("UPDATE siem_events SET count=99 WHERE event_no=1")
        r=await self.manager.get("/ui/api/siem/events/1")
        self.assertEqual(r.json()["error"],"siem_integrity")
        r=await self.manager.get("/ui/api/siem/events")
        self.assertEqual(r.status_code,503)
    async def test_worker_atomic_rollback(self):
        await self.send()
        with patch("app.siem.reconcile",side_effect=RuntimeError("fixture")):
            r=await self.manager.post("/ui/api/siem/process",json={});self.assertEqual(r.status_code,500)
        self.assertEqual((await self.search())["events"],[])
        self.assertEqual((await self.overview())["queue"]["pending"]["n"],1)
        self.assertEqual((await self.tick())["events"],4)
    async def test_rotation_old_queued_historical_only(self):
        old=self.asset["agent_token"];await self.send()
        r=await self.manager.post("/ui/api/assets/"+self.asset["id"]+"/rotate",json={"expected_revision":1})
        self.assertEqual(r.status_code,200);self.asset["agent_token"]=r.json()["agent_token"]
        self.assertEqual((await self.send(token=old)).status_code,401)
        self.assertEqual((await self.tick())["events"],4)
        self.assertEqual(await self.cases(),[])
        self.assertEqual((await self.send()).status_code,200);await self.tick()
        x=await self.case();self.assertEqual(x["signal"],"present")
        await self.manager.post("/ui/api/assets/"+self.asset["id"]+"/disable",json={"expected_revision":2})
        self.assertEqual((await self.case())["signal"],"inactive")
    async def test_retention_and_gap_fail_closed(self):
        with patch("app.siem.EVENT_LIMIT",2):
            await self.send();r=await self.tick();self.assertEqual(r["pruned"],2)
            ov=await self.overview();self.assertEqual(ov["retained"],2);self.assertGreater(ov["stats"]["gap_until"],self.clock())
        self.clock.advance(86401);self.manager=await self.login("lab-a-manager")
        self.assertEqual((await self.search())["events"],[])
        r=await self.tick();self.assertEqual(r["pruned"],2);self.assertEqual((await self.overview())["stats"]["pruned"],4)
    async def test_archive_and_restore(self):
        await self.send();await self.tick()
        self.clock.advance(5);await self.send(2)
        with self.db.tx() as c:
            record=export_tenant(self.s,c,"lab-a")
        self.assertTrue(verify_archive(self.s,record));record["archive"]["events"][0]["count"]=99
        self.assertFalse(verify_archive(self.s,record))
        root=Path(self.root.name);arc=root/"backup.enc";dest=root/"candidate.db"
        backup(self.db,self.keys,arc);restore_candidate(arc,dest,ledger_export(self.db,self.keys),self.keys)
        with Database(sqlite_path=dest).tx() as c:
            self.assertEqual(c.one("SELECT state FROM siem_queue")["state"],"held")
            self.assertEqual(c.one("SELECT count(*) n FROM siem_stream")["n"],0)
            self.assertEqual(c.one("SELECT count(*) n FROM siem_events")["n"],4)
            self.assertEqual(c.one("SELECT signal FROM soc_incidents LIMIT 1")["signal"],"unknown")
    async def test_migration_v5_and_mfa(self):
        with self.db.tx(True) as c:
            for k in ("siem_collector_report","siem_runtime","siem_events","siem_queue","siem_stream","siem_stats"):c.execute("DROP TABLE "+k)
            c.execute("DELETE FROM schema_migrations WHERE version>=6")
        self.assertEqual(migrate_sqlite(self.path),{"version":8,"changed":True})
        self.assertEqual(migrate_sqlite(self.path),{"version":8,"changed":False})
        with self.db.tx() as c:assert_schema(c);self.assertEqual(c.one("SELECT count(*) n FROM assets")["n"],1)
        self.s.policy=Policy(require_manager_mfa_for_identity_admin=True)
        self.assertEqual((await self.send()).status_code,200)
        r=await self.manager.post("/ui/api/siem/process",json={});self.assertEqual(r.status_code,403)
    async def test_late_batch_indexed_without_live_case(self):
        await self.send();self.clock.advance(301)
        self.assertEqual((await self.tick())["events"],4)
        self.assertEqual(await self.cases(),[])
        d=await self.overview();self.assertEqual(d["pipeline"]["late"],4)
        self.assertEqual(d["pipeline"]["mean_seconds"],301.0)
    async def test_concurrent_workers_exactly_once(self):
        await self.send()
        out=await asyncio.gather(self.tick(),self.tick())
        self.assertEqual(sorted(x["events"] for x in out),[0,4])
        self.assertEqual(len((await self.search())["events"]),4)
        self.assertEqual((await self.case())["occurrences"],1)
    async def test_concurrent_same_batch(self):
        body=self.body()
        a,b=await asyncio.gather(self.send(body=body),self.send(body=body))
        self.assertEqual([a.status_code,b.status_code],[200,200])
        self.assertEqual(sorted([a.json()["duplicate"],b.json()["duplicate"]]),[False,True])
        self.assertEqual((await self.tick())["events"],4)

class EventClient(unittest.TestCase):
    def test_exact_retry_and_separate_model(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"events.json";token="lab32a_"+"A"*43;sent=[]
            def failed(req):
                sent.append(req.content);self.assertEqual(req.url.path,"/agent/v1/events");raise httpx.ReadTimeout("fixture")
            with httpx.Client(base_url="https://127.0.0.1:9443",transport=httpx.MockTransport(failed)) as c:
                with self.assertRaisesRegex(AgentError,"TRANSPORT_FAILURE"):
                    run_once(c,token,path,lambda seq,now:scenario(seq,now,"auth_burst"),lambda:1800000000,model=Batch)
            def ack(req):
                sent.append(req.content);return httpx.Response(200,json={"sequence":1,"duplicate":True,"received":1800000000})
            with httpx.Client(base_url="https://127.0.0.1:9443",transport=httpx.MockTransport(ack)) as c:
                r=run_once(c,token,path,lambda seq,now:scenario(seq,now,"normal"),lambda:1800000030,model=Batch)
            self.assertTrue(r["duplicate"]);self.assertEqual(sent[0],sent[1])
            self.assertEqual(load_state(path,token,Batch)["last_ack"],1);self.assertNotIn(token,path.read_text())
            with self.assertRaisesRegex(AgentError,"STATE_INVALID"):load_state(path,token)
    def test_operator_tick_export_verify(self):
        import io
        from contextlib import redirect_stdout
        from app.cli import setup,main,credentials_path
        from app.crypto import load_keyring
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/"lab";setup(root)
            records=json.loads(credentials_path(root).read_text());r=next(x for x in records if x["login"]=="lab-a-manager")
            s=Service(Database(sqlite_path=root/"lab.db"),load_keyring(root/"keys.json"))
            token=s.login(r["login"],r["password"])["access_token"];a=Assets(s).create(token,"vm-cli-siem")
            Siem(s).ingest(a["agent_token"],scenario(1,s.now(),"normal"))
            def cmd(*args):
                out=io.StringIO()
                with patch("sys.argv",["app.cli","--dir",str(root),*args]),redirect_stdout(out):main()
                return json.loads(out.getvalue())
            self.assertEqual(cmd("siem-tick")["events"],3)
            self.assertEqual(cmd("siem-export","lab-a","archive.json")["exported"],3)
            self.assertEqual(cmd("siem-verify","archive.json")["verified"],True)
