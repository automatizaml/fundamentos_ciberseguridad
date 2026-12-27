"""SOC v1.4: motor puro, ASGI, SQLite, autorización, secuencia y cuarentena."""
import asyncio
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
import httpx
from app.api import create_app
from app.assets import Assets
from app.agent_collect import synthetic
from app.backup import backup,ledger_export,restore_candidate
from app.config import Policy
from app.crypto import new_keyring
from app.db import Database,init_sqlite
from app.migrations import migrate_sqlite,assert_schema
from app.service import Service,seed
from app.soc import Soc
from app.soc_rules import Rules,evaluate
from tests.test_mfa import Clock,ORIGIN,H

class RuleTests(unittest.TestCase):
    def signals(self,**changes):
        now=1800000000
        sample={**synthetic(1,now).model_dump(),**changes}
        return evaluate(Rules(),0,{"enabled":True,"sample_no":1,"received":now,"payload":sample},now)
    def test_threshold_boundaries(self):
        for disk,state,sev in [(84,"clear","info"),(85,"present","warning"),(94,"present","warning"),(95,"present","critical"),(None,"unknown","info")]:
            v=self.signals(disk_used_pct=disk)["disk_capacity"]
            self.assertEqual((v["signal"],v["severity"]),(state,sev))
        self.assertEqual(self.signals(cert_days_remaining=0)["certificate_expiry"]["severity"],"critical")
        self.assertEqual(self.signals(cert_days_remaining=15)["certificate_expiry"]["signal"],"clear")
    def test_correlation_no_causal_claim(self):
        v=self.signals(disk_used_pct=97,memory_used_pct=88)
        self.assertEqual(v["multiple_signals"]["signal"],"present")
        self.assertEqual(v["multiple_signals"]["value"],["disk_capacity","memory_pressure"])
        self.assertEqual(v["multiple_signals"]["severity"],"warning")
        self.assertEqual(self.signals(disk_used_pct=97,memory_used_pct=None)["multiple_signals"]["signal"],"unknown")
    def test_rule_validation(self):
        for conf in ({"disk_warning":99},{"disk_warning":90,"disk_critical":90},{"enabled":["disk_capacity","disk_capacity"]},{"stale_seconds":True},{"required_services":["foo"]},{"expression":"1+1"}):
            with self.assertRaises(ValueError):Rules.model_validate(conf)
    def test_stale_unknown_and_disabled(self):
        now=1800000000
        a={"enabled":True,"sample_no":1,"received":now,"payload":synthetic(1,now).model_dump()}
        v=evaluate(Rules(),0,a,now+181)
        self.assertEqual(v["agent_stale"]["signal"],"present");self.assertEqual(v["disk_capacity"]["signal"],"unknown")
        v=evaluate(Rules(),0,{**a,"enabled":False},now)
        self.assertTrue(all(x["signal"]=="inactive" for x in v.values()))
    def test_service_contract(self):
        now=1800000000
        a={"enabled":True,"sample_no":1,"received":now,"payload":synthetic(1,now).model_dump()}
        self.assertEqual(evaluate(Rules(required_services=["docker"]),0,a,now)["required_service"]["signal"],"unknown")
        a["payload"]["services"]["docker"]="not_active"
        self.assertEqual(evaluate(Rules(required_services=["docker"]),0,a,now)["required_service"]["signal"],"present")

class SocContract(unittest.IsolatedAsyncioTestCase):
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
        r=await self.manager.post("/ui/api/assets",json={"label":"vm-soc-fixture"});self.assertEqual(r.status_code,201);self.asset=r.json()
    async def asyncTearDown(self):
        for c in self.clients:await c.aclose()
        self.root.cleanup()
    def client(self,headers=None):
        c=httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app,raise_app_exceptions=False),base_url=ORIGIN,headers=headers or {})
        self.clients.append(c);return c
    async def login(self,name):
        c=self.client(H);r=await c.post("/ui/api/login",json={"login":name,"password":self.records[name]["password"]})
        self.assertEqual(r.status_code,200);return c
    def body(self,seq,**changes):return {**synthetic(seq,self.clock()).model_dump(),**changes}
    async def send(self,seq=1,body=None,**changes):
        c=self.client({"Authorization":"Agent "+self.asset["agent_token"]})
        return await c.post("/agent/v1/heartbeat",json=body if body is not None else self.body(seq,**changes))
    async def overview(self,c=None):
        r=await (c or self.manager).get("/ui/api/soc");self.assertEqual(r.status_code,200,r.text);return r.json()
    async def case(self,rule="disk_capacity",c=None):
        return next(x for x in (await self.overview(c))["cases"] if x["rule"]==rule and x["workflow"]!="resolved")
    async def detail(self,x,c=None):
        r=await (c or self.manager).get("/ui/api/soc/"+x["id"]);self.assertEqual(r.status_code,200,r.text);return r.json()
    async def change(self,x,op,c=None,**body):
        return await (c or self.manager).post("/ui/api/soc/"+x["id"]+"/"+op,json={"expected_revision":x["revision"],**body})
    async def disk(self):
        r=await self.send(disk_used_pct=97);self.assertEqual(r.status_code,200,r.text);return await self.case()
    async def test_group_replay_and_escalation(self):
        body=self.body(1,disk_used_pct=88)
        self.assertEqual((await self.send(body=body)).status_code,200)
        x=await self.case();self.assertEqual(x["occurrences"],1)
        self.assertTrue((await self.send(body=body)).json()["duplicate"])
        self.assertEqual((await self.case())["occurrences"],1)
        self.clock.advance(30)
        self.assertEqual((await self.send(2,disk_used_pct=98)).status_code,200)
        y=await self.case();self.assertEqual(x["id"],y["id"]);self.assertEqual(y["occurrences"],2);self.assertEqual(y["peak"],"critical")
        d=await self.detail(y);self.assertEqual([e["kind"] for e in d["events"]],["escalated","opened"])
        self.assertEqual(len(d["case"]["first_evidence_sha256"]),64)
        self.assertNotIn(self.asset["agent_token"],json.dumps(d))
        self.assertEqual((await self.manager.get("/ui/api/audit/check")).json()["status"],"valid")
    async def test_scope_assignment_and_reassignment(self):
        x=await self.disk();editor=await self.login("lab-a-editor");other=await self.login("lab-b-manager");reader=await self.login("lab-a-reader")
        self.assertEqual((await self.overview(editor))["cases"],[])
        self.assertNotIn("rules",await self.overview(editor));self.assertEqual((await self.overview(other))["cases"],[])
        self.assertEqual((await reader.get("/ui/api/soc")).status_code,403)
        self.assertEqual((await other.get("/ui/api/soc/"+x["id"])).status_code,404)
        self.assertEqual((await self.change(x,"assign",owner=self.records["lab-b-editor"]["uid"])).status_code,404)
        self.assertEqual((await self.change(x,"assign",owner=self.records["lab-a-reader"]["uid"])).status_code,404)
        self.assertEqual((await self.change(x,"assign",c=editor,owner=self.records["lab-a-editor"]["uid"])).status_code,403)
        self.assertEqual((await self.change(x,"assign",owner=self.records["lab-a-editor"]["uid"])).status_code,200)
        y=await self.case(c=editor)
        self.assertEqual((await self.detail(y,editor))["case"]["owner_login"],"lab-a-editor")
        self.assertEqual((await self.change(y,"transition",c=editor,workflow="acknowledged")).status_code,200)
        y=await self.case()
        self.assertEqual((await self.change(y,"assign",owner=None)).status_code,200)
        self.assertEqual((await editor.get("/ui/api/soc/"+x["id"])).status_code,404)
        self.assertEqual((await self.overview(editor))["notifications"],[])
    async def test_workflow_retest_and_recurrence(self):
        x=await self.disk()
        self.assertEqual((await self.change(x,"transition",workflow="resolved",confirm=True)).status_code,409)
        for state in ("acknowledged","investigating"):
            self.assertEqual((await self.change(x,"transition",workflow=state)).status_code,200);x=await self.case()
        self.assertEqual((await self.change(x,"transition",workflow="resolved",confirm=True)).json()["error"],"soc_unverified")
        self.clock.advance(30);self.assertEqual((await self.send(2,disk_used_pct=42)).status_code,200)
        y=await self.case();self.assertEqual(y["signal"],"clear")
        self.assertEqual((await self.change(x,"transition",workflow="resolved",confirm=True)).json()["error"],"soc_stale")
        self.assertEqual((await self.change(y,"transition",workflow="resolved",confirm=False)).status_code,422)
        self.assertEqual((await self.change(y,"transition",workflow="resolved",confirm=True)).status_code,200)
        closed=(await self.detail(y))["case"];self.assertEqual(closed["resolution"],"recovered")
        self.assertEqual((await self.change(closed,"action",action="validate_retest",outcome="completed")).status_code,409)
        self.clock.advance(30);await self.send(3,disk_used_pct=97)
        self.assertNotEqual((await self.case())["id"],x["id"])
    async def test_stale_sweep_and_no_false_clear(self):
        x=await self.disk();self.clock.advance(181)
        r=await self.manager.post("/ui/api/soc/sweep",json={});self.assertEqual(r.status_code,200,r.text)
        self.assertEqual((await self.case())["signal"],"unknown")
        y=await self.case("agent_stale");self.assertEqual(y["occurrences"],1)
        await self.manager.post("/ui/api/soc/sweep",json={})
        self.assertEqual((await self.case("agent_stale"))["occurrences"],1)
        self.assertEqual((await self.case())["id"],x["id"])
        await self.send(2,disk_used_pct=42)
        self.assertEqual((await self.case("agent_stale"))["signal"],"clear")
        self.assertEqual((await self.case())["signal"],"clear")
    async def test_close_rechecks_staleness(self):
        x=await self.disk()
        for state in ("acknowledged","investigating"):
            await self.change(x,"transition",workflow=state);x=await self.case()
        self.clock.advance(30);await self.send(2,disk_used_pct=42);x=await self.case()
        self.clock.advance(181)
        self.assertEqual((await self.change(x,"transition",workflow="resolved",confirm=True)).json()["error"],"soc_unverified")
    async def test_rule_changes_and_csrf(self):
        x=await self.disk();d=await self.overview();conf=d["rules"]
        self.assertEqual((await self.manager.put("/ui/api/soc/rules",headers={"Origin":"https://foreign.test"},json={"expected_revision":0,"config":conf})).status_code,403)
        self.assertEqual((await self.manager.put("/ui/api/soc/rules",json={"expected_revision":0,"config":{**conf,"disk_critical":80}})).status_code,422)
        conf["enabled"].remove("disk_capacity")
        r=await self.manager.put("/ui/api/soc/rules",json={"expected_revision":0,"config":conf})
        self.assertEqual(r.status_code,200,r.text)
        self.assertEqual((await self.case())["signal"],"inactive")
        self.assertEqual((await self.manager.put("/ui/api/soc/rules",json={"expected_revision":0,"config":conf})).status_code,409)
        editor=await self.login("lab-a-editor")
        self.assertEqual((await editor.put("/ui/api/soc/rules",json={"expected_revision":1,"config":conf})).status_code,403)
        self.assertEqual((await editor.post("/ui/api/soc/sweep",json={})).status_code,403)
    async def test_cas_concurrency_and_event_retention(self):
        x=await self.disk()
        r1,r2=await asyncio.gather(self.change(x,"action",action="capacity_review",outcome="planned"),self.change(x,"action",action="capacity_review",outcome="blocked"))
        self.assertEqual(sorted([r1.status_code,r2.status_code]),[200,409])
        x=await self.case()
        for i in range(50):
            r=await self.change(x,"action",action="evidence_review",outcome="completed");self.assertEqual(r.status_code,200)
            x["revision"]=r.json()["revision"]
        d=await self.detail(x)
        self.assertEqual(len(d["events"]),48);self.assertEqual(d["case"]["event_index"],52)
        self.assertEqual(d["case"]["first_evidence"]["value"],97)
        self.assertEqual((await self.manager.get("/ui/api/audit/check")).json()["status"],"valid")
    async def test_overflow_preserves_heartbeat(self):
        with patch("app.soc.CASE_LIMIT",1):
            r=await self.send(disk_used_pct=97,memory_used_pct=99);self.assertEqual(r.status_code,200)
            d=await self.overview();self.assertEqual(len(d["cases"]),1)
            self.assertGreaterEqual(d["overflow"]["n"],2)
    async def test_asset_rotation_retirement(self):
        x=await self.disk();aid=self.asset["id"]
        r=await self.manager.post("/ui/api/assets/"+aid+"/rotate",json={"expected_revision":1})
        self.assertEqual(r.status_code,200);self.assertEqual((await self.case())["signal"],"unknown")
        r=await self.manager.post("/ui/api/assets/"+aid+"/disable",json={"expected_revision":2})
        self.assertEqual(r.status_code,200);self.assertEqual((await self.case())["signal"],"inactive")
        x=await self.case()
        for state in ("acknowledged","investigating","resolved"):
            self.assertEqual((await self.change(x,"transition",workflow=state,confirm=True)).status_code,200)
            if state!="resolved":x=await self.case()
        self.assertEqual((await self.detail(x))["case"]["resolution"],"retired")
    async def test_restore_quarantine(self):
        x=await self.disk();root=Path(self.root.name);arc=root/"backup.enc";dst=root/"candidate.db"
        backup(self.db,self.keys,arc);restore_candidate(arc,dst,ledger_export(self.db,self.keys),self.keys)
        with Database(sqlite_path=dst).tx() as c:
            self.assertEqual(c.one("SELECT signal FROM soc_incidents WHERE id=?",(x["id"],))["signal"],"unknown")
            self.assertEqual(c.one("SELECT status FROM system_state")["status"],"RESTORE_PENDING")
    async def test_migrate_v4_preserves_inventory(self):
        with self.db.tx(True) as c:
            for k in ("siem_collector_report","siem_runtime","siem_events","siem_queue","siem_stream","siem_stats","soc_events","soc_incidents","soc_policy","soc_overflow"):c.execute("DROP TABLE "+k)
            c.execute("DELETE FROM schema_migrations WHERE version>=5")
        self.assertEqual(migrate_sqlite(self.path),{"version":8,"changed":True})
        self.assertEqual(migrate_sqlite(self.path),{"version":8,"changed":False})
        with self.db.tx() as c:assert_schema(c);self.assertEqual(c.one("SELECT count(*) n FROM assets")["n"],1)
        self.assertEqual((await self.send(disk_used_pct=97)).status_code,200);self.assertEqual((await self.case())["signal"],"present")
    async def test_manager_mfa_and_machine_separation(self):
        self.s.policy=Policy(require_manager_mfa_for_identity_admin=True)
        self.assertEqual((await self.manager.post("/ui/api/soc/sweep",json={})).json()["error"],"mfa_enrollment_required")
        self.assertEqual((await self.send(disk_used_pct=97)).status_code,200)
        c=self.client({"Authorization":"Agent "+self.asset["agent_token"],"X-Lab32-Request":"1"})
        self.assertEqual((await c.get("/ui/api/soc")).status_code,401)
    async def test_tampered_evidence_and_timeline_fail_closed(self):
        x=await self.disk()
        url="/ui/api/soc/"+x["id"]
        with self.db.tx(True) as c:
            original=c.one("SELECT first_evidence FROM soc_incidents WHERE id=?",(x["id"],))["first_evidence"]
            c.execute("UPDATE soc_incidents SET first_evidence=? WHERE id=?",("{}",x["id"]))
        self.assertEqual((await self.manager.get(url)).json()["error"],"soc_integrity")
        with self.db.tx(True) as c:
            c.execute("UPDATE soc_incidents SET first_evidence=? WHERE id=?",(original,x["id"]))
            c.execute("UPDATE soc_events SET details=? WHERE incident=?",("{}",x["id"]))
        self.assertEqual((await self.manager.get(url)).json()["error"],"soc_integrity")
        self.assertEqual((await self.change(x,"action",action="evidence_review",outcome="planned")).json()["error"],"soc_integrity")
        with self.db.tx() as c:self.assertEqual(c.one("SELECT revision FROM soc_incidents WHERE id=?",(x["id"],))["revision"],x["revision"])
    async def test_heartbeat_atomic_case_failure(self):
        with patch("app.soc.reconcile_asset",side_effect=RuntimeError("fixture")):
            self.assertEqual((await self.send(disk_used_pct=97)).status_code,500)
        self.assertEqual((await self.overview())["cases"],[])
        self.assertEqual((await self.send(disk_used_pct=97)).status_code,200)
        self.assertEqual((await self.case())["occurrences"],1)


class OperatorSweep(unittest.TestCase):
    def test_cli_sweep_fixture(self):
        import io,time
        from contextlib import redirect_stdout
        from app.cli import setup,main,credentials_path
        from app.crypto import load_keyring
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)/"lab";setup(root)
            records=json.loads(credentials_path(root).read_text())
            manager=next(r for r in records if r["login"]=="lab-a-manager")
            s=Service(Database(sqlite_path=root/"lab.db"),load_keyring(root/"keys.json"),clock=lambda:int(time.time())-200)
            token=s.login(manager["login"],manager["password"])["access_token"]
            asset=Assets(s).create(token,"vm-cli")
            Assets(s).heartbeat(asset["agent_token"],synthetic(1,s.now()))
            out=io.StringIO()
            with patch("sys.argv",["app.cli","--dir",str(root),"soc-sweep"]),redirect_stdout(out):main()
            self.assertEqual(json.loads(out.getvalue())["opened"],1)
            with s.db.tx() as c:self.assertEqual(c.one("SELECT rule FROM soc_incidents")["rule"],"agent_stale")
