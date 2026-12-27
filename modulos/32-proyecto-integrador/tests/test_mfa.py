"""MFA de aula: pruebas reales de transacciones, RFC 6238, aislamiento y recuperación."""
import asyncio
import base64
import copy
import sqlite3
import tempfile
import unittest
from pathlib import Path
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidTag
import httpx
from app.api import create_app
from app.backup import backup, ledger_export, restore_candidate
from app.config import Policy
from app.crypto import new_keyring, token_digest
from app.db import Database, init_sqlite
from app.mfa import totp, match, seal_factor, open_factor, RECOVERY_COUNT
from app.migrations import migrate_sqlite, assert_schema
from app.service import Service, seed

ORIGIN="https://127.0.0.1:9443"
H={"Origin":ORIGIN,"X-Lab32-Request":"1"}

class Clock:
    stamp=1800000000
    def __call__(self): return self.stamp
    def advance(self,seconds=60): self.stamp+=seconds

class Vectors(unittest.TestCase):
    def test_rfc6238_vectors(self):
        # RFC 6238 Apéndice B. Vectores públicos, 8 dígitos.
        cases=[(59,"94287082","46119246","90693936"),
               (1111111109,"07081804","68084774","25091201"),
               (1111111111,"14050471","67062674","99943326"),
               (1234567890,"89005924","91819424","93441116"),
               (2000000000,"69279037","90698825","38618901"),
               (20000000000,"65353130","77737706","47863826")]
        for stamp,*expected in cases:
            values=[totp(b"12345678901234567890",stamp,8,hashes.SHA1()),
                totp(b"12345678901234567890123456789012",stamp,8,hashes.SHA256()),
                totp(b"1234567890123456789012345678901234567890123456789012345678901234",stamp,8,hashes.SHA512())]
            self.assertEqual(values,expected)
    def test_time_window_and_replay(self):
        secret=b"12345678901234567890"; stamp=1800000000
        code=totp(secret,stamp)
        self.assertEqual(match(secret,code,stamp),stamp//30)
        self.assertIsNone(match(secret,code,stamp,stamp//30))
        self.assertEqual(match(secret,totp(secret,stamp-30),stamp),stamp//30-1)
        self.assertIsNone(match(secret,totp(secret,stamp-90),stamp))
        self.assertIsNone(match(secret,"\u0661"*6,stamp))
    def test_factor_aad(self):
        keys=new_keyring(); secret=b"synthetic-key-20byte"
        kid,nonce,ct=seal_factor(keys,"lab-a","uid-a","enr-a",secret)
        row={"kid":kid,"nonce":nonce,"ct":ct,"enrollment":"enr-a"}
        self.assertEqual(open_factor(keys,"lab-a","uid-a",row),secret)
        for tenant,uid,r in [("lab-b","uid-a",row),("lab-a","uid-b",row),
                              ("lab-a","uid-a",{**row,"enrollment":"enr-b"})]:
            with self.assertRaises(InvalidTag): open_factor(keys,tenant,uid,r)

class MfaContract(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        cls.root=tempfile.TemporaryDirectory(); cls.path=Path(cls.root.name)/"base.db"
        init_sqlite(cls.path)
        cls.records={r["login"]:r for r in seed(Database(sqlite_path=cls.path))}
        cls.keys=new_keyring()
    @classmethod
    def tearDownClass(cls): cls.root.cleanup()
    async def asyncSetUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path2=Path(self.tmp.name)/"db"
        from contextlib import closing
        with closing(sqlite3.connect(self.path)) as src, closing(sqlite3.connect(self.path2)) as dst:
            src.backup(dst)
        self.db=Database(sqlite_path=self.path2);self.clock=Clock()
        self.s=Service(self.db,copy.deepcopy(self.keys),clock=self.clock)
        self.app=create_app(self.s);self.clients=[]
    async def asyncTearDown(self):
        for c in self.clients: await c.aclose()
        self.tmp.cleanup()
    def client(self):
        c=httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app,raise_app_exceptions=False),
            base_url=ORIGIN,headers=H)
        self.clients.append(c);return c
    async def log(self,name="lab-a-reader",factor=None,expected=200,password=None,path="/ui/api/login"):
        c=self.client();r=await c.post(path,json={"login":name,"password":password or self.records[name]["password"],
                                                   **({"factor":factor} if factor is not None else {})})
        self.assertEqual(r.status_code,expected,r.json().get("error") if r.status_code!=200 else "")
        return c,r
    async def start(self,c,name="lab-a-reader",factor=None,expected=200,password=None):
        r=await c.post("/ui/api/mfa/start",json={"password":password or self.records[name]["password"],
                                               **({"factor":factor} if factor is not None else {})})
        self.assertEqual(r.status_code,expected,r.json().get("error"))
        return r
    def decode(self,r): return base64.b32decode(r.json()["secret_base32"])
    async def confirm(self,c,r,secret,expected=200,code=None):
        res=await c.post("/ui/api/mfa/confirm",json={"enrollment":r.json()["enrollment"],"code":code or totp(secret,self.clock.stamp)})
        self.assertEqual(res.status_code,expected,res.json().get("error"))
        return res
    async def activate(self,name="lab-a-reader"):
        c,_=await self.log(name);start=await self.start(c,name);secret=self.decode(start)
        res=await self.confirm(c,start,secret);self.clock.advance()
        return secret,res.json()["recovery_codes"]
    async def test_enroll_encrypt_confirm_revoke(self):
        c,_=await self.log();other,_=await self.log()
        start=await self.start(c);secret=self.decode(start)
        self.assertEqual(len(secret),20)
        self.assertFalse((await c.get("/ui/api/mfa")).json()["enabled"])
        with self.db.tx() as cx:
            row=cx.one("SELECT * FROM mfa_pending")
            self.assertNotEqual(bytes(row["ct"]),secret)
            self.assertNotIn(secret,bytes(row["ct"]))
        res=await self.confirm(c,start,secret);codes=res.json()["recovery_codes"]
        self.assertEqual(len(set(codes)),RECOVERY_COUNT)
        self.assertEqual((await other.get("/ui/api/me")).status_code,401)
        self.assertEqual((await c.get("/ui/api/me")).status_code,401)
        self.assertIn("max-age=0",res.headers["set-cookie"].lower())
        with self.db.tx() as cx:
            self.assertEqual(cx.one("SELECT count(*) AS n FROM mfa_pending")["n"],0)
            vals=[x["digest"] for x in cx.all("SELECT digest FROM mfa_recovery")]
            self.assertEqual(len(vals),RECOVERY_COUNT)
            self.assertFalse(set(vals)&set(codes))
        mgr,_=await self.log("lab-a-manager")
        log=(await mgr.get("/ui/api/audit")).text
        self.assertNotIn(start.json()["secret_base32"],log)
        self.assertTrue(all(code not in log for code in codes))
        self.assertEqual((await mgr.get("/ui/api/audit/check")).json()["status"],"valid")
    async def test_password_first_and_totp_replay(self):
        secret,codes=await self.activate()
        _,r=await self.log(expected=401)
        self.assertEqual(r.json()["error"],"mfa_required")
        _,r=await self.log(factor=totp(secret,self.clock.stamp),password="wrong",expected=401)
        self.assertEqual(r.json()["error"],"invalid_credentials")
        code=totp(secret,self.clock.stamp)
        c,r=await self.log(factor=code)
        self.assertNotIn("access_token",r.json())
        _,r=await self.log(factor=code,expected=401,path="/login")
        self.assertEqual(r.json()["error"],"invalid_factor")
        self.assertEqual((await c.get("/ui/api/mfa")).json()["recovery_remaining"],RECOVERY_COUNT)
    async def test_confirm_code_consumed(self):
        c,_=await self.log();r=await self.start(c);secret=self.decode(r)
        await self.confirm(c,r,secret)
        await self.log(factor=totp(secret,self.clock.stamp),expected=401)
        self.clock.advance()
        await self.log(factor=totp(secret,self.clock.stamp))
    async def test_totp_concurrent_consumption(self):
        secret,_=await self.activate();code=totp(secret,self.clock.stamp)
        cs=[self.client(),self.client()]
        rs=await asyncio.gather(*(c.post("/ui/api/login",json={"login":"lab-a-reader",
            "password":self.records["lab-a-reader"]["password"],"factor":code}) for c in cs))
        self.assertEqual(sorted(r.status_code for r in rs),[200,401])
    async def test_one_use_recovery_concurrent_and_wrong_password(self):
        _,codes=await self.activate()
        await self.log(factor=codes[0],expected=401,password="wrong")
        cs=[self.client(),self.client()]
        rs=await asyncio.gather(*(c.post("/ui/api/login",json={"login":"lab-a-reader",
            "password":self.records["lab-a-reader"]["password"],"factor":codes[0]}) for c in cs))
        self.assertEqual(sorted(r.status_code for r in rs),[200,401])
        c=cs[[r.status_code for r in rs].index(200)]
        self.assertEqual((await c.get("/ui/api/mfa")).json()["recovery_remaining"],RECOVERY_COUNT-1)
        await self.log(factor=codes[0],expected=401)
    async def test_pending_is_bound_to_session_and_expiry(self):
        c,_=await self.log();other,_=await self.log()
        r=await self.start(c);secret=self.decode(r)
        await self.confirm(other,r,secret,409)
        self.clock.advance(301)
        await self.confirm(c,r,secret,409)
        self.assertFalse((await c.get("/ui/api/mfa")).json()["enabled"])
    async def test_new_pending_supersedes_old(self):
        c,_=await self.log();r=await self.start(c);s1=self.decode(r)
        r2=await self.start(c);s2=self.decode(r2)
        self.assertNotEqual(s1,s2)
        await self.confirm(c,r,s1,409)
        await self.confirm(c,r2,s2)
    async def test_reauth_and_rate_limit_persist(self):
        c,_=await self.log()
        for _ in range(6):
            await self.start(c,password="wrong",expected=403)
        await self.start(c,expected=429)
        self.clock.advance()
        await self.start(c)
    async def test_bad_code_not_enable(self):
        c,_=await self.log();r=await self.start(c);secret=self.decode(r)
        bad=next(x for x in ("000000","111111","222222","333333") if match(secret,x,self.clock.stamp) is None)
        await self.confirm(c,r,secret,401,bad)
        self.assertFalse((await c.get("/ui/api/mfa")).json()["enabled"])
        await self.confirm(c,r,secret)
    async def test_replacement_requires_proof_and_preserves_previous_until_commit(self):
        old,codes=await self.activate()
        c,_=await self.log(factor=codes[0])
        r=await self.start(c,expected=401);self.assertEqual(r.json()["error"],"mfa_required")
        pending=await self.start(c,factor=codes[1]);new=self.decode(pending)
        # Still authenticates old factor while pending; same account in another session.
        old_session,_=await self.log(factor=totp(old,self.clock.stamp))
        res=await self.confirm(c,pending,new)
        self.assertEqual((await old_session.get("/ui/api/me")).status_code,401)
        self.clock.advance()
        await self.log(factor=codes[2],expected=401)
        await self.log(factor=totp(new,self.clock.stamp))
        self.assertNotEqual(set(res.json()["recovery_codes"]),set(codes))
    async def test_rotate_recovery_codes_requires_fresh_totp(self):
        secret,codes=await self.activate()
        c,_=await self.log(factor=totp(secret,self.clock.stamp))
        r=await c.post("/ui/api/mfa/rotate",json={"password":self.records["lab-a-reader"]["password"],"factor":codes[0]})
        self.assertEqual(r.status_code,422)
        payload={"password":self.records["lab-a-reader"]["password"],"factor":totp(secret,self.clock.stamp)}
        self.assertEqual((await c.post("/ui/api/mfa/rotate",json=payload)).status_code,401)
        self.clock.advance(30);payload["factor"]=totp(secret,self.clock.stamp)
        res=await c.post("/ui/api/mfa/rotate",json=payload);self.assertEqual(res.status_code,200)
        self.assertEqual((await c.get("/ui/api/me")).status_code,401)
        await self.log(factor=codes[1],expected=401)
        await self.log(factor=res.json()["recovery_codes"][0])
    async def test_manager_mfa_policy(self):
        self.s.policy=Policy(require_manager_mfa_for_identity_admin=True)
        c,_=await self.log("lab-a-manager")
        r=await c.post("/ui/api/users",json={"alias":"testuser","role":"reader"})
        self.assertEqual(r.status_code,403);self.assertEqual(r.json()["error"],"mfa_enrollment_required")
        start=await self.start(c,"lab-a-manager");secret=self.decode(start)
        await self.confirm(c,start,secret)
        self.clock.advance()
        c,_=await self.log("lab-a-manager",factor=totp(secret,self.clock.stamp))
        self.assertEqual((await c.post("/ui/api/users",json={"alias":"testuser","role":"reader"})).status_code,201)
    async def test_csrf_owner_and_no_public_secret_read(self):
        c,_=await self.log()
        body={"password":self.records["lab-a-reader"]["password"]}
        r=await c.post("/ui/api/mfa/start",headers={"Origin":"https://evil.invalid"},json=body)
        self.assertEqual(r.status_code,403)
        self.assertEqual((await c.post("/ui/api/mfa/start",json={**body,"uid":self.records["lab-b-reader"]["uid"]})).status_code,422)
        r=await self.start(c);secret=self.decode(r)
        b,_=await self.log("lab-b-reader")
        await self.confirm(b,r,secret,409)
        self.assertFalse((await b.get("/ui/api/mfa")).json()["enabled"])
        self.assertNotIn(r.json()["secret_base32"],(await c.get("/ui/api/mfa")).text)
    async def test_bearer_login_requires_factor(self):
        secret,_=await self.activate()
        await self.log(expected=401,path="/login")
        c,r=await self.log(factor=totp(secret,self.clock.stamp),path="/login")
        t=r.json()["access_token"]
        self.assertEqual((await c.get("/me",headers={"Authorization":"Bearer "+t})).status_code,200)
    async def test_restore_drops_pending_and_recovery_quarantine(self):
        secret,codes=await self.activate()
        c,_=await self.log(factor=codes[0])
        await self.start(c,factor=codes[1])
        archive=Path(self.tmp.name)/"backup.enc";candidate=Path(self.tmp.name)/"candidate"
        backup(self.db,self.keys,archive)
        # Una copia anterior contiene el código siguiente; el restore nunca debe reintroducirlo.
        await self.log(factor=codes[2])
        result=restore_candidate(archive,candidate,ledger_export(self.db,self.keys),self.keys)
        self.assertEqual(result["state"],"RESTORE_PENDING")
        with Database(sqlite_path=candidate).tx() as cx:
            self.assertEqual(cx.one("SELECT count(*) AS n FROM mfa_active")["n"],1)
            self.assertEqual(cx.one("SELECT count(*) AS n FROM mfa_pending")["n"],0)
            self.assertEqual(cx.one("SELECT count(*) AS n FROM mfa_recovery")["n"],0)

class MigrationV3(unittest.TestCase):
    def test_v2_upgrade_retains_existing_accounts(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"v2.db";db=Database(sqlite_path=p)
            with sqlite3.connect(p) as c:
                c.executescript((Path(__file__).parents[1]/"app/schema_sqlite.sql").read_text())
                c.executescript("""ALTER TABLE users ADD COLUMN revision INTEGER NOT NULL DEFAULT 1 CHECK(revision>=1);
                 CREATE INDEX idx_users_tenant ON users(tenant,login);
                 CREATE INDEX idx_sessions_uid ON sessions(tenant,uid,revoked,expires);
                 CREATE TABLE schema_migrations(version INTEGER PRIMARY KEY CHECK(version>0));
                 INSERT INTO schema_migrations VALUES(1),(2);""")
            records=seed(db);self.assertEqual(migrate_sqlite(p),{"version":7,"changed":True})
            with db.tx() as c: assert_schema(c);self.assertEqual(c.one("SELECT count(*) AS n FROM users")["n"],6)
            s=Service(db,new_keyring());rec=records[0]
            self.assertIn("access_token",s.login(rec["login"],rec["password"]))
            self.assertEqual(migrate_sqlite(p),{"version":7,"changed":False})
