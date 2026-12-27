"""Pruebas de nueva administración usando sólo fixtures SQLite de vida acotada."""
import asyncio
import copy
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
import httpx
from app.api import create_app
from app.config import Policy
from app.crypto import new_keyring
from app.db import Database, init_sqlite
from app.identity import Identity
from app.service import Service, seed, Rechazo
from app.migrations import migrate_sqlite, assert_schema

ORIGIN="https://127.0.0.1:9443"
H={"Origin":ORIGIN,"X-Lab32-Request":"1"}

class IdentityContract(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        cls.base=tempfile.TemporaryDirectory()
        cls.path=Path(cls.base.name)/"base.db"; init_sqlite(cls.path)
        cls.records={x["login"]:x for x in seed(Database(sqlite_path=cls.path))}
        cls.keys=new_keyring()
    @classmethod
    def tearDownClass(cls): cls.base.cleanup()
    async def asyncSetUp(self):
        self.tmp=tempfile.TemporaryDirectory();path=Path(self.tmp.name)/"lab.db"
        from contextlib import closing
        with closing(sqlite3.connect(self.path)) as src, closing(sqlite3.connect(path)) as dst: src.backup(dst)
        self.db=Database(sqlite_path=path); self.s=Service(self.db,copy.deepcopy(self.keys))
        self.app=create_app(self.s); self.clients=[]
    async def asyncTearDown(self):
        for c in self.clients: await c.aclose()
        self.tmp.cleanup()
    def client(self):
        c=httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app,raise_app_exceptions=False),
            base_url=ORIGIN,headers={"X-Lab32-Request":"1"})
        self.clients.append(c); return c
    async def login(self,name,password=None):
        c=self.client()
        r=await c.post("/ui/api/login",headers=H,json={"login":name,"password":password or self.records[name]["password"]})
        self.assertEqual(r.status_code,200,r.text); return c
    def target(self,name): return "/ui/api/users/"+self.records[name]["uid"]
    async def change(self,c,name,revision=1,role="reader",enabled=True):
        return await c.put(self.target(name),headers=H,json={"expected_revision":revision,"role":role,"enabled":enabled})
    async def new(self,c,alias="analista",role="editor"):
        return await c.post("/ui/api/users",headers=H,json={"alias":alias,"role":role})
    async def test_create_and_login_new_identity(self):
        c=await self.login("lab-a-manager")
        r=await self.new(c); self.assertEqual(r.status_code,201,r.text)
        body=r.json(); self.assertEqual(body["login"],"lab-a-user-analista")
        pw=body["initial_password"]; self.assertGreaterEqual(len(pw),24)
        listing=await c.get("/ui/api/users")
        self.assertNotIn(pw,listing.text); self.assertNotIn("password",listing.text)
        self.assertEqual(len(listing.json()["users"]),4)
        with self.db.tx() as cx:
            stored=cx.one("SELECT password FROM users WHERE id=?",(body["id"],))["password"]
            self.assertNotEqual(stored,pw)
        new=await self.login(body["login"],pw)
        r=await new.post("/ui/api/docs",headers=H,json={"purpose":"operations","text":"texto sintético"})
        self.assertEqual(r.status_code,201)
        self.assertNotIn(pw,(await c.get("/ui/api/audit")).text)
    async def test_create_conflict_invalid_and_cross_tenant(self):
        c=await self.login("lab-a-manager"); b=await self.login("lab-b-manager")
        self.assertEqual((await self.new(c)).status_code,201)
        self.assertEqual((await self.new(c)).status_code,409)
        self.assertEqual((await self.new(b)).status_code,201)
        for body in ({"alias":"analista","role":"manager"},{"alias":"../x","role":"reader"},
                     {"alias":"analista","role":"reader","tenant":"lab-b"}):
            self.assertEqual((await c.post("/ui/api/users",headers=H,json=body)).status_code,422)
        self.assertNotIn("lab-b-user",(await c.get("/ui/api/users")).text)
    async def test_no_non_manager_mutation(self):
        c=await self.login("lab-a-editor")
        self.assertEqual((await self.new(c)).status_code,403)
        self.assertEqual((await self.change(c,"lab-a-reader")).status_code,403)
        self.assertEqual((await c.post(self.target("lab-a-reader")+"/revoke",headers=H,json={})).status_code,403)
        self.assertEqual(len((await c.get("/ui/api/users")).json()["users"]),1)
    async def test_manager_protected_and_tenant_hidden(self):
        c=await self.login("lab-a-manager")
        for uid,expected in (("lab-a-manager",403),("lab-b-editor",404),("lab-b-manager",404)):
            self.assertEqual((await self.change(c,uid,enabled=False)).status_code,expected)
            self.assertEqual((await c.post(self.target(uid)+"/revoke",headers=H,json={})).status_code,expected)
    async def test_role_downgrade_and_stale_revision(self):
        c=await self.login("lab-a-manager"); e=await self.login("lab-a-editor")
        t=e.cookies.get("__Host-lab32")
        res=await self.change(c,"lab-a-editor")
        self.assertEqual(res.status_code,200,res.text)
        self.assertEqual(res.json(),{"revision":2,"changed":True,"revoked_sessions":1})
        self.assertEqual((await e.get("/ui/api/me")).status_code,401)
        self.assertEqual((await e.get("/me",headers={"Authorization":"Bearer "+t})).status_code,401)
        stale=await self.change(c,"lab-a-editor",role="editor")
        self.assertEqual(stale.status_code,409)
        e=await self.login("lab-a-editor")
        self.assertEqual((await e.get("/ui/api/me")).json()["role"],"reader")
        self.assertEqual((await e.post("/ui/api/docs",headers=H,json={"purpose":"operations","text":"ficticio"})).status_code,403)
    async def test_disable_enable_does_not_revive_sessions(self):
        c=await self.login("lab-a-manager"); e=await self.login("lab-a-reader")
        self.assertEqual((await self.change(c,"lab-a-reader",enabled=False)).status_code,200)
        self.assertEqual((await e.get("/ui/api/me")).status_code,401)
        blocked=await self.client().post("/ui/api/login",headers=H,json={"login":"lab-a-reader","password":self.records["lab-a-reader"]["password"]})
        self.assertEqual(blocked.status_code,401)
        self.assertEqual((await self.change(c,"lab-a-reader",revision=2)).status_code,200)
        self.assertEqual((await e.get("/ui/api/me")).status_code,401)
        await self.login("lab-a-reader")
    async def test_noop_no_revocation(self):
        c=await self.login("lab-a-manager"); e=await self.login("lab-a-reader")
        r=await self.change(c,"lab-a-reader")
        self.assertEqual(r.json(),{"revision":1,"changed":False,"revoked_sessions":0})
        self.assertEqual((await e.get("/ui/api/me")).status_code,200)
    async def test_revoke_target_and_others(self):
        m=await self.login("lab-a-manager"); c=await self.login("lab-a-reader"); d=await self.login("lab-a-reader")
        self.assertEqual((await c.get("/ui/api/settings")).json()["active_sessions"],2)
        r=await c.post("/ui/api/sessions/revoke-others",headers=H,json={})
        self.assertEqual(r.json()["revoked_sessions"],1)
        self.assertEqual((await c.get("/ui/api/me")).status_code,200)
        self.assertEqual((await d.get("/ui/api/me")).status_code,401)
        r=await m.post(self.target("lab-a-reader")+"/revoke",headers=H,json={})
        self.assertEqual(r.json()["revoked_sessions"],1)
        self.assertEqual((await c.get("/ui/api/me")).status_code,401)
        self.assertEqual((await m.get("/ui/api/audit/check")).json()["status"],"valid")
    async def test_admin_csrf_and_payload(self):
        c=await self.login("lab-a-manager")
        self.assertEqual((await c.post("/ui/api/users",json={"alias":"nuevo","role":"reader"})).status_code,403)
        self.assertEqual((await c.put(self.target("lab-a-editor"),headers={"Origin":"https://example.invalid","X-Lab32-Request":"1"},
            json={"expected_revision":1,"role":"reader","enabled":True})).status_code,403)
        self.assertEqual((await c.post("/ui/api/sessions/revoke-others",json={})).status_code,403)
        for invalid in ({"expected_revision":True,"role":"reader","enabled":True},
                        {"expected_revision":1,"role":"reader","enabled":1},
                        {"expected_revision":1,"role":"manager","enabled":True}):
            self.assertEqual((await c.put(self.target("lab-a-editor"),headers=H,json=invalid)).status_code,422)
    async def test_concurrent_cas(self):
        c=await self.login("lab-a-manager")
        responses=await asyncio.gather(self.change(c,"lab-a-editor",role="reader"),
                                       self.change(c,"lab-a-editor",role="editor",enabled=False))
        self.assertEqual(sorted(x.status_code for x in responses),[200,409])
        rows=(await c.get("/ui/api/users")).json()["users"]
        row=next(r for r in rows if r["login"]=="lab-a-editor")
        self.assertEqual(row["revision"],2)
    async def test_concurrent_duplicate_and_cap(self):
        self.s.policy=Policy(tenant_user_limit=4)
        c=await self.login("lab-a-manager")
        results=await asyncio.gather(self.new(c,"primero"),self.new(c,"segundo"))
        self.assertEqual(sorted(r.status_code for r in results),[201,409])
        self.assertEqual(len((await c.get("/ui/api/users")).json()["users"]),4)
    async def test_config_applied_and_unknown_bounded(self):
        self.s.policy=Policy(session_seconds=300,session_limit=1,login_attempts=3)
        manager=await self.login("lab-a-manager")
        cfg=(await manager.get("/ui/api/settings")).json()
        self.assertEqual(cfg["policy"]["session_seconds"],300)
        self.assertEqual(cfg["schema_version"],6)
        p=await self.client().post("/ui/api/login",headers=H,json={"login":"lab-a-manager","password":self.records["lab-a-manager"]["password"]})
        self.assertEqual(p.status_code,429)
        for n in range(4):
            r=await self.client().post("/ui/api/login",headers=H,json={"login":"unknown"+str(n),"password":"wrong"})
            self.assertEqual(r.status_code,401 if n<3 else 429)
        with self.db.tx() as c:
            self.assertEqual(c.one("SELECT count(*) AS n FROM attempts")["n"],2)

class MigrationPolicy(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.path=Path(self.tmp.name)/"legacy.db"
    def tearDown(self): self.tmp.cleanup()
    def legacy(self):
        # Base v1 real utilizado por el módulo, no una imitación incompleta.
        with sqlite3.connect(self.path) as c:
            c.executescript((Path(__file__).parents[1]/"app/schema_sqlite.sql").read_text())
        self.db=Database(sqlite_path=self.path)
    def test_migrate_legacy_preserves_data_and_sessions(self):
        self.legacy(); records=seed(self.db); keys=new_keyring();s=Service(self.db,keys)
        rec=next(r for r in records if r["login"]=="lab-a-editor")
        # Legacy v1 session seeded explicitly; new login requires v3.
        from app.crypto import token_digest
        import secrets
        t=secrets.token_urlsafe(32)
        with self.db.tx(True) as c:
            c.execute("INSERT INTO sessions(token_hash,tenant,uid,expires) VALUES(?,?,?,?)",
                      (token_digest(t),rec["tenant"],rec["uid"],s.now()+900))
        d=s.create(t,"operations","texto de esquema anterior")
        before=s.read(t,d["id"])
        with self.db.tx() as c: self.assertRaises(sqlite3.OperationalError,assert_schema,c)
        self.assertEqual(migrate_sqlite(self.path),{"version":6,"changed":True})
        self.assertEqual(migrate_sqlite(self.path),{"version":6,"changed":False})
        with self.db.tx() as c: assert_schema(c)
        self.assertEqual(s.read(t,d["id"]),before)
        self.assertEqual(Identity(s).users(t)["users"][0]["revision"],1)
    def test_rollback_ddl_if_index_exists(self):
        self.legacy()
        with self.db.tx(True) as c: c.execute("CREATE INDEX idx_users_tenant ON users(tenant)")
        with self.assertRaises(sqlite3.OperationalError): migrate_sqlite(self.path)
        with self.db.tx() as c:
            self.assertNotIn("revision",{r["name"] for r in c.all("PRAGMA table_info(users)")})
            self.assertIsNone(c.one("SELECT name FROM sqlite_master WHERE name='schema_migrations'"))
    def test_invalid_schema_does_not_create_file(self):
        with self.assertRaises(sqlite3.OperationalError): migrate_sqlite(self.path)
        self.assertFalse(self.path.exists())
        with sqlite3.connect(self.path): pass
        with self.assertRaises(ValueError): migrate_sqlite(self.path)
    def test_future_version_refused(self):
        init_sqlite(self.path)
        with Database(sqlite_path=self.path).tx(True) as c: c.execute("INSERT INTO schema_migrations VALUES(7)")
        with self.assertRaises(ValueError): migrate_sqlite(self.path)
    def test_quarantine_preserved(self):
        self.legacy()
        with self.db.tx(True) as c: c.execute("UPDATE system_state SET status='RESTORE_PENDING'")
        migrate_sqlite(self.path)
        with self.db.tx() as c: self.assertEqual(c.one("SELECT status FROM system_state")["status"],"RESTORE_PENDING")
    def test_policy_strict(self):
        p=self.path.with_suffix(".toml")
        p.write_text("[policy]\nsession_seconds=300\ntenant_user_limit=3\n")
        self.assertEqual(Policy.load(p).session_seconds,300)
        for content in ("[policy]\nsession_seconds=1","[policy]\nsession_limit=true",
                        "[policy]\nunknown=1","[other]\nvalue=1","[policy]\n"+"#"*4100):
            p.write_text(content)
            with self.assertRaises(ValueError): Policy.load(p)

    def test_factory_requires_explicit_migration_and_valid_config(self):
        from unittest.mock import patch
        from app.api import factory
        from app.crypto import write_private,canonical
        self.legacy()
        root=self.path.parent
        self.path.rename(root/"lab.db"); self.path=root/"lab.db"
        write_private(root/"keys.json",canonical(new_keyring()))
        with patch.dict("os.environ",{"LAB32_DIR":str(root),"LAB32_DSN_FILE":"","LAB32_CONFIG_FILE":""}):
            # Empty path intentionally not allowed, use environment without these optional keys.
            import os
            os.environ.pop("LAB32_DSN_FILE"); os.environ.pop("LAB32_CONFIG_FILE")
            with self.assertRaises(sqlite3.OperationalError): factory()
            migrate_sqlite(self.path)
            self.assertIsNotNone(factory())
            cfg=root/"policy.toml";cfg.write_text("[policy]\nsession_seconds=0")
            os.environ["LAB32_CONFIG_FILE"]=str(cfg)
            with self.assertRaises(ValueError): factory()
