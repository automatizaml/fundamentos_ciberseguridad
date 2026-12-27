"""Contrato ASGI, datos sintéticos y transacciones de inventario."""
import asyncio
import copy
import sqlite3
import tempfile
import unittest
from pathlib import Path
from contextlib import closing
import httpx
from app.api import create_app
from app.assets import Assets
from app.agent_collect import synthetic
from app.backup import backup,ledger_export,restore_candidate
from app.config import Policy
from app.crypto import new_keyring
from app.db import Database,init_sqlite
from app.migrations import migrate_sqlite
from app.service import Service,seed
from tests.test_mfa import Clock,ORIGIN,H

class AssetContract(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory();cls.base=Path(cls.tmp.name)/"base.db"
        init_sqlite(cls.base);cls.records={r["login"]:r for r in seed(Database(sqlite_path=cls.base))}
    @classmethod
    def tearDownClass(cls): cls.tmp.cleanup()
    async def asyncSetUp(self):
        self.root=tempfile.TemporaryDirectory();self.path=Path(self.root.name)/"db"
        with closing(sqlite3.connect(self.base)) as src,closing(sqlite3.connect(self.path)) as dst: src.backup(dst)
        self.db=Database(sqlite_path=self.path);self.clock=Clock();self.keys=new_keyring()
        self.s=Service(self.db,self.keys,clock=self.clock,policy=Policy(tenant_asset_limit=2,session_seconds=1800))
        self.app=create_app(self.s);self.clients=[]
        self.manager=await self.login("lab-a-manager")
    async def asyncTearDown(self):
        for c in self.clients: await c.aclose()
        self.root.cleanup()
    def client(self,headers=None):
        c=httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app,raise_app_exceptions=False),base_url=ORIGIN,headers=headers or {})
        self.clients.append(c);return c
    async def login(self,name):
        c=self.client(H);r=await c.post("/ui/api/login",json={"login":name,"password":self.records[name]["password"]})
        self.assertEqual(r.status_code,200);return c
    async def create(self,label="vm-fixture"):
        r=await self.manager.post("/ui/api/assets",json={"label":label})
        self.assertEqual(r.status_code,201,r.text if r.status_code!=201 else "")
        self.assertIn("no-store",r.headers["cache-control"]);return r.json()
    def body(self,seq=1,**changes):
        return {**synthetic(seq,self.clock()).model_dump(),**changes}
    async def send(self,key,seq=1,body=None,headers=None):
        c=self.client({"Authorization":"Agent "+key,**(headers or {})})
        return await c.post("/agent/v1/heartbeat",json=self.body(seq) if body is None else body)
    async def test_scope_and_secret(self):
        item=await self.create();key=item["agent_token"]
        r=await self.manager.get("/ui/api/assets")
        self.assertNotIn(key,r.text);self.assertEqual(r.json()["assets"][0]["state"],"pending")
        other=await self.login("lab-b-manager")
        self.assertEqual((await other.get("/ui/api/assets")).json()["assets"],[])
        self.assertEqual((await other.get("/ui/api/assets/"+item["id"])).status_code,404)
        self.assertEqual((await other.post("/ui/api/assets/"+item["id"]+"/rotate",json={"expected_revision":1})).status_code,404)
        reader=await self.login("lab-a-reader")
        self.assertEqual((await reader.get("/ui/api/assets")).status_code,403)
        self.assertEqual((await reader.post("/ui/api/assets",json={"label":"forbidden"})).status_code,403)
        self.assertNotIn(key,self.path.read_bytes().decode(errors="ignore"))
        with self.db.tx() as c:
            row=c.one("SELECT token_hash FROM agent_credentials")
            self.assertEqual(len(row["token_hash"]),64);self.assertNotEqual(row["token_hash"],key)
    async def test_auth_separation(self):
        key=(await self.create())["agent_token"]
        for headers in ({"Origin":ORIGIN},{"Cookie":"x=y"},{"Authorization":"Bearer "+key}):
            self.assertEqual((await self.send(key,headers=headers)).status_code,401)
        self.assertEqual((await self.send("lab32a_"+"A"*43)).status_code,401)
        self.assertEqual((await self.manager.post("/ui/api/assets",headers={"Origin":"https://foreign.test"},json={"label":"other"})).status_code,403)
        c=self.client({"Authorization":"Agent "+key,"X-Lab32-Request":"1"})
        self.assertEqual((await c.get("/ui/api/assets")).status_code,401)
    async def test_payload_validation(self):
        key=(await self.create())["agent_token"]
        for changes in ({"ip":"192.0.2.1"},{"memory_used_pct":101},{"sequence":True},{"services":{"ssh":"active"}},{"observed_at":str(self.clock())}):
            self.assertEqual((await self.send(key,body=self.body(**changes))).status_code,422)
        c=self.client({"Authorization":"Agent "+key})
        self.assertEqual((await c.post("/agent/v1/heartbeat",json={"x":"a"*5000})).status_code,413)
    async def test_sequence_and_time(self):
        key=(await self.create())["agent_token"];body=self.body()
        self.assertEqual((await self.send(key,seq=2)).status_code,409)
        first=await self.send(key,body=body);self.assertEqual(first.status_code,200)
        self.assertFalse(first.json()["duplicate"])
        self.clock.advance(5)
        dup=await self.send(key,body=body);self.assertTrue(dup.json()["duplicate"])
        self.assertEqual(dup.json()["received"],first.json()["received"])
        self.assertEqual((await self.send(key,body={**body,"disk_used_pct":99})).status_code,409)
        self.assertEqual((await self.send(key,seq=2)).status_code,429)
        self.clock.advance(30)
        self.assertEqual((await self.send(key,body=self.body(2,observed_at=self.clock()-301))).status_code,422)
        self.assertEqual((await self.send(key,seq=2)).status_code,200)
        self.assertEqual((await self.send(key,body=body)).status_code,409)
    async def test_rotation_disable(self):
        item=await self.create();key=item["agent_token"];url="/ui/api/assets/"+item["id"]
        self.assertEqual((await self.send(key)).status_code,200)
        rotate=await self.manager.post(url+"/rotate",json={"expected_revision":1})
        self.assertEqual(rotate.status_code,200);new=rotate.json()["agent_token"]
        self.assertEqual((await self.send(key)).status_code,401)
        d=(await self.manager.get(url)).json();self.assertEqual(d["asset"]["state"],"pending")
        self.assertEqual(len(d["samples"]),1)
        self.assertEqual((await self.send(new)).status_code,200)
        self.assertEqual((await self.manager.post(url+"/disable",json={"expected_revision":1})).status_code,409)
        self.assertEqual((await self.manager.post(url+"/disable",json={"expected_revision":2})).status_code,200)
        self.assertEqual((await self.send(new)).status_code,401)
        self.assertEqual((await self.manager.get(url)).json()["asset"]["state"],"disabled")
    async def test_quota_and_concurrent_replay(self):
        item=await self.create()
        self.assertEqual((await self.manager.post("/ui/api/assets",json={"label":"vm-fixture"})).status_code,409)
        await self.create("vm-fixture-2")
        self.assertEqual((await self.manager.post("/ui/api/assets",json={"label":"vm-fixture-3"})).status_code,409)
        a,b=await asyncio.gather(self.send(item["agent_token"]),self.send(item["agent_token"]))
        self.assertEqual([a.status_code,b.status_code],[200,200])
        self.assertEqual(sorted([a.json()["duplicate"],b.json()["duplicate"]]),[False,True])
    async def test_retention_and_stale(self):
        item=await self.create();key=item["agent_token"];url="/ui/api/assets/"+item["id"]
        for seq in range(1,51):
            self.clock.advance(30);Assets(self.s).heartbeat(key,synthetic(seq,self.clock()))
        d=(await self.manager.get(url)).json()
        self.assertEqual(len(d["samples"]),48);self.assertEqual(d["samples"][-1]["sequence"],3)
        self.assertEqual(d["asset"]["state"],"reported")
        self.clock.advance(181)
        last=synthetic(50,self.clock()-181)
        self.assertTrue(Assets(self.s).heartbeat(key,last)["duplicate"])
        self.assertEqual((await self.manager.get(url)).json()["asset"]["state"],"stale")
        self.assertEqual((await self.manager.get("/ui/api/audit/check")).json()["status"],"valid")
    async def test_findings(self):
        item=await self.create();key=item["agent_token"]
        self.assertEqual((await self.send(key,body=self.body(disk_used_pct=97,cert_days_remaining=0,memory_used_pct=None))).status_code,200)
        x=(await self.manager.get("/ui/api/assets/"+item["id"])).json()["asset"]
        self.assertEqual(x["state"],"critical")
        self.assertEqual({a["code"] for a in x["findings"]},{"disk_capacity","certificate_expiry","metrics_unknown"})
    async def test_restore_revokes(self):
        item=await self.create();self.assertEqual((await self.send(item["agent_token"])).status_code,200)
        root=Path(self.root.name);arc=root/"backup.enc";dest=root/"candidate.db"
        backup(self.db,self.keys,arc);restore_candidate(arc,dest,ledger_export(self.db,self.keys),self.keys)
        with Database(sqlite_path=dest).tx() as c:
            self.assertEqual(c.one("SELECT count(*) n FROM agent_credentials")["n"],0)
            self.assertEqual(c.one("SELECT enabled FROM assets")["enabled"],0)
            self.assertEqual(c.one("SELECT count(*) n FROM agent_samples")["n"],1)
    async def test_manager_mfa_policy(self):
        self.s.policy=Policy(require_manager_mfa_for_identity_admin=True)
        r=await self.manager.post("/ui/api/assets",json={"label":"mfa-required"})
        self.assertEqual(r.status_code,403)
        self.assertEqual(r.json()["error"],"mfa_enrollment_required")
    async def test_upgrade_v3(self):
        with self.db.tx(True) as c:
            for t in ("siem_collector_report","siem_runtime","siem_events","siem_queue","siem_stream","siem_stats","soc_events","soc_incidents","soc_policy","soc_overflow","agent_samples","agent_credentials","assets"): c.execute("DROP TABLE "+t)
            c.execute("DELETE FROM schema_migrations WHERE version>=4")
        self.assertEqual(migrate_sqlite(self.path),{"version":8,"changed":True})
        self.assertEqual(migrate_sqlite(self.path),{"version":8,"changed":False})
        self.assertEqual((await self.manager.get("/ui/api/assets")).status_code,200)
        with self.db.tx() as c: self.assertEqual(c.one("SELECT count(*) n FROM users")["n"],6)
