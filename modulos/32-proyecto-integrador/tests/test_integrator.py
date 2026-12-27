"""Pruebas reales de API ASGI, SQLite, AES-GCM, concurrencia y restore, sin red."""
from concurrent.futures import ThreadPoolExecutor
import asyncio
import copy
import hashlib
import json
import secrets
import sqlite3
import tempfile
import unittest
from pathlib import Path
from cryptography.exceptions import InvalidTag
import httpx
from app.api import create_app,MAX_BODY
from app.crypto import new_keyring,password_hash,password_ok,encrypt,decrypt,sha,seal,unseal,write_private,validate_keyring
from app.db import Database,init_sqlite
from app.service import Service,seed,Rechazo
from app.backup import backup,restore_candidate,ledger_export,audit_check

class Clock:
    t=1800000000
    def __call__(self): return self.t

class Suite(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory()
        cls.root=Path(cls.tmp.name); cls.base=cls.root/"base.db"
        init_sqlite(cls.base); cls.records=seed(Database(sqlite_path=cls.base)); cls.keys=new_keyring()
        cls.passwords={r["login"]:r["password"] for r in cls.records}
    @classmethod
    def tearDownClass(cls): cls.tmp.cleanup()
    async def asyncSetUp(self):
        self.d=tempfile.TemporaryDirectory(); self.path=Path(self.d.name)/"lab.db"
        from contextlib import closing
        with closing(sqlite3.connect(self.base)) as src, closing(sqlite3.connect(self.path)) as dst: src.backup(dst)
        self.db=Database(sqlite_path=self.path);self.clock=Clock();self.s=Service(self.db,copy.deepcopy(self.keys),self.clock)
        self.api=create_app(self.s)
        self.client=httpx.AsyncClient(transport=httpx.ASGITransport(app=self.api,raise_app_exceptions=False),base_url="http://lab.test")
        self.tokens={}
    async def asyncTearDown(self):
        await self.client.aclose(); self.d.cleanup()
    async def token(self,who):
        if who not in self.tokens:
            r=await self.client.post("/login",json={"login":who,"password":self.passwords[who]})
            self.assertEqual(r.status_code,200,r.text); self.tokens[who]=r.json()["access_token"]
        return self.tokens[who]
    async def request(self,method,path,who=None,**kw):
        headers=kw.pop("headers",{})
        if who: headers["Authorization"]="Bearer "+await self.token(who)
        return await self.client.request(method,path,headers=headers,**kw)
    async def doc(self,who="lab-a-editor",purpose="operations",text="ficticio alfa beta"):
        r=await self.request("POST","/docs",who,json={"purpose":purpose,"text":text})
        self.assertEqual(r.status_code,201,r.text); return r.json()
    async def test_readiness(self):
        for path in ("/live","/ready"): self.assertEqual((await self.client.get(path)).status_code,200)
    async def test_openapi_disabled(self):
        for path in ("/docs/swagger","/openapi.json","/redoc"): self.assertIn((await self.client.get(path)).status_code,(404,401,422))
    async def test_auth_missing(self): self.assertEqual((await self.client.get("/me")).status_code,401)
    async def test_auth_wrong_format(self): self.assertEqual((await self.client.get("/me",headers={"Authorization":"Bearer bad"})).status_code,401)
    async def test_duplicate_auth(self):
        t=await self.token("lab-a-reader")
        r=await self.client.get("/me",headers=[("Authorization","Bearer "+t),("Authorization","Bearer "+t)])
        self.assertEqual(r.status_code,401)
    async def test_auth_digest_only(self):
        t=await self.token("lab-a-reader")
        with self.db.tx() as c:
            r=c.one("SELECT token_hash FROM sessions")
            self.assertEqual(r["token_hash"],sha(t.encode())); self.assertNotEqual(r["token_hash"],t)
    async def test_password_not_plain(self):
        with self.db.tx() as c:
            r=c.one("SELECT password FROM users WHERE login=?",("lab-a-reader",))
            self.assertNotEqual(r["password"],self.passwords["lab-a-reader"])
            self.assertTrue(password_ok(self.passwords["lab-a-reader"],r["password"]))
    async def test_unknown_wrong_same(self):
        a=await self.client.post("/login",json={"login":"lab-a-reader","password":"wrong"})
        b=await self.client.post("/login",json={"login":"no-such-user","password":"wrong"})
        self.assertEqual((a.status_code,a.json()),(b.status_code,b.json()))
    async def test_logout(self):
        t=await self.token("lab-a-reader")
        self.assertEqual((await self.request("POST","/logout","lab-a-reader",json={})).status_code,204)
        self.assertEqual((await self.client.get("/me",headers={"Authorization":"Bearer "+t})).status_code,401)
    async def test_expiry(self):
        await self.token("lab-a-reader"); self.clock.t+=900
        self.assertEqual((await self.request("GET","/me","lab-a-reader")).status_code,401)
    async def test_disabled_user(self):
        await self.token("lab-a-reader")
        with self.db.tx(True) as c: c.execute("UPDATE users SET enabled=0 WHERE login=?",("lab-a-reader",))
        self.assertEqual((await self.request("GET","/me","lab-a-reader")).status_code,401)
    async def test_login_limit(self):
        for _ in range(8):
            self.assertEqual((await self.client.post("/login",json={"login":"lab-a-reader","password":"wrong"})).status_code,401)
        self.assertEqual((await self.client.post("/login",json={"login":"lab-a-reader","password":"wrong"})).status_code,429)
    async def test_window_reset(self):
        await self.token("lab-a-reader");self.clock.t+=60
        r=await self.client.post("/login",json={"login":"lab-a-reader","password":self.passwords["lab-a-reader"]})
        self.assertEqual(r.status_code,200)
        with self.db.tx() as c: self.assertEqual(c.one("SELECT count FROM attempts")["count"],1)
    async def test_session_cap(self):
        for i in range(6):
            r=await self.client.post("/login",json={"login":"lab-a-reader","password":self.passwords["lab-a-reader"]})
            self.assertEqual(r.status_code,200 if i<5 else 429)
    async def test_untrusted_host(self):
        self.assertEqual((await self.client.get("/live",headers={"Host":"unknown.test"})).status_code,400)
    async def test_body_limit(self):
        r=await self.client.post("/login",content=b"x"*(MAX_BODY+1),headers={"Content-Type":"application/json"})
        self.assertEqual(r.status_code,413)
    async def test_content_encoding(self):
        r=await self.client.post("/login",content=b"{}",headers={"Content-Type":"application/json","Content-Encoding":"gzip"})
        self.assertEqual(r.status_code,415)
    async def test_content_type(self):
        self.assertEqual((await self.client.post("/login",content=b"{}")).status_code,415)
    async def test_validation_redacted(self):
        r=await self.client.post("/login",json={"login":"x","password":"SYNTHETIC_MARKER","extra":True})
        self.assertEqual((r.status_code,r.json()),(422,{"error":"invalid_request"}));self.assertNotIn("MARKER",r.text)
    async def test_create_read_roundtrip(self):
        d=await self.doc();r=await self.request("GET","/docs/"+d["id"],"lab-a-reader")
        self.assertEqual(r.json()["text"],"ficticio alfa beta")
        self.assertEqual(r.json()["digest"],sha(b"ficticio alfa beta"))
    async def test_reader_cannot_create(self):
        r=await self.request("POST","/docs","lab-a-reader",json={"purpose":"hr","text":"doc"})
        self.assertEqual(r.status_code,403)
    async def test_tenant_body_forbidden(self):
        r=await self.request("POST","/docs","lab-a-editor",json={"purpose":"operations","text":"doc","tenant":"lab-b"})
        self.assertEqual(r.status_code,422)
    async def test_tenant_header_ignored(self):
        r=await self.request("GET","/me","lab-a-reader",headers={"X-Tenant":"lab-b"})
        self.assertEqual(r.json()["tenant"],"lab-a")
    async def test_cross_tenant_read(self):
        d=await self.doc();self.assertEqual((await self.request("GET","/docs/"+d["id"],"lab-b-manager")).status_code,404)
    async def test_cross_tenant_update(self):
        d=await self.doc();r=await self.request("PUT","/docs/"+d["id"],"lab-b-manager",json={"expected_version":1,"text":"nuevo"})
        self.assertEqual(r.status_code,404)
    async def test_hr_private_reader(self):
        d=await self.doc(purpose="hr")
        self.assertEqual((await self.request("GET","/docs/"+d["id"],"lab-a-reader")).status_code,404)
        self.assertEqual((await self.request("GET","/docs/"+d["id"],"lab-a-manager")).status_code,200)
    async def test_list_filtered(self):
        d=await self.doc();await self.doc("lab-b-editor");await self.doc(purpose="hr")
        r=await self.request("GET","/docs?purpose=operations","lab-a-reader")
        self.assertEqual([x["id"] for x in r.json()],[d["id"]])
    async def test_list_hr_private(self):
        await self.doc(purpose="hr")
        self.assertEqual((await self.request("GET","/docs?purpose=hr","lab-a-reader")).json(),[])
    async def test_strict_version(self):
        d=await self.doc()
        for v in (True,"1",0):
            self.assertEqual((await self.request("PUT","/docs/"+d["id"],"lab-a-editor",json={"expected_version":v,"text":"new"})).status_code,422)
    async def test_cas_stale(self):
        d=await self.doc();url="/docs/"+d["id"]
        r=await self.request("PUT",url,"lab-a-editor",json={"expected_version":1,"text":"new"})
        self.assertEqual(r.json()["version"],2)
        self.assertEqual((await self.request("PUT",url,"lab-a-editor",json={"expected_version":1,"text":"stale"})).status_code,409)
    async def test_cas_threaded(self):
        d=await self.doc(); t=await self.token("lab-a-editor")
        def attempt(x):
            try: return self.s.update(t,d["id"],1,x)["version"]
            except Rechazo as ex: return ex.status
        with ThreadPoolExecutor(2) as pool: results=list(pool.map(attempt,["x","y"]))
        self.assertEqual(sorted(results),[2,409])
        with self.db.tx() as c: self.assertEqual(c.one("SELECT count(*) AS n FROM versions")["n"],2)
    async def test_readonly_mutation(self):
        d=await self.doc()
        r=await self.request("PUT","/docs/"+d["id"],"lab-a-reader",json={"expected_version":1,"text":"new"})
        self.assertEqual(r.status_code,403)
    async def test_nonowner_editor(self):
        d=await self.doc("lab-a-manager")
        self.assertEqual((await self.request("PUT","/docs/"+d["id"],"lab-a-editor",json={"expected_version":1,"text":"new"})).status_code,403)
    async def test_multibyte_limit_rolls_back(self):
        r=await self.request("POST","/docs","lab-a-editor",json={"purpose":"operations","text":"á"*40000})
        self.assertEqual(r.status_code,422)
        with self.db.tx() as c: self.assertEqual(c.one("SELECT count(*) AS n FROM docs")["n"],0)
    async def test_aead_tamper(self):
        d=await self.doc()
        with self.db.tx(True) as c:
            v=c.one("SELECT ct FROM versions")
            ct=bytearray(v["ct"]);ct[-1]^=1;c.execute("UPDATE versions SET ct=?",(bytes(ct),))
        r=await self.request("GET","/docs/"+d["id"],"lab-a-reader")
        self.assertEqual(r.status_code,500);self.assertNotIn("ficticio",r.text)
    async def test_ciphertext_at_rest(self):
        await self.doc(text="LAB_UNIQUE_PLAINTEXT")
        with self.db.tx() as c:
            ct=c.one("SELECT ct FROM versions")["ct"]
        self.assertNotIn(b"LAB_UNIQUE_PLAINTEXT",ct)
    async def test_key_rotation(self):
        d=await self.doc();self.s.keys["data"]["k2"]=secrets.token_hex(32);self.s.keys["active"]="k2"
        self.assertEqual((await self.request("GET","/docs/"+d["id"],"lab-a-reader")).status_code,200)
        d2=await self.doc()
        with self.db.tx() as c: self.assertEqual(c.one("SELECT kid FROM versions WHERE doc=?",(d2["id"],))["kid"],"k2")
    async def test_intent_idempotency(self):
        d=await self.doc();url="/docs/"+d["id"]+"/intent"
        body={"version":1,"digest":d["digest"],"idempotency_key":"idem-lab-1","confirm":True}
        a=await self.request("POST",url,"lab-a-reader",json=body);b=await self.request("POST",url,"lab-a-reader",json=body)
        self.assertEqual(a.status_code,200)
        self.assertEqual(a.json()["intent_id"],b.json()["intent_id"]);self.assertTrue(b.json()["replayed"])
    async def test_intent_conflict(self):
        d=await self.doc();url="/docs/"+d["id"]+"/intent"
        body={"version":1,"digest":d["digest"],"idempotency_key":"idem-lab-1","confirm":True}
        await self.request("POST",url,"lab-a-reader",json=body)
        body["digest"]="0"*64
        self.assertEqual((await self.request("POST",url,"lab-a-reader",json=body)).status_code,409)
    async def test_intent_stale(self):
        d=await self.doc();url="/docs/"+d["id"]
        await self.request("PUT",url,"lab-a-editor",json={"expected_version":1,"text":"nuevo"})
        r=await self.request("POST",url+"/intent","lab-a-reader",json={"version":1,"digest":d["digest"],"idempotency_key":"idem-lab-1","confirm":True})
        self.assertEqual(r.status_code,409)
    async def test_intent_confirmation(self):
        d=await self.doc();r=await self.request("POST","/docs/"+d["id"]+"/intent","lab-a-reader",json={"version":1,"digest":d["digest"],"idempotency_key":"idem-lab-1","confirm":False})
        self.assertEqual(r.status_code,422)
    async def test_intent_wrong_digest(self):
        d=await self.doc();r=await self.request("POST","/docs/"+d["id"]+"/intent","lab-a-reader",json={"version":1,"digest":"0"*64,"idempotency_key":"idem-lab-1","confirm":True})
        self.assertEqual(r.status_code,409)
    async def test_suppression_roles(self):
        d=await self.doc();url="/docs/"+d["id"]
        self.assertEqual((await self.request("DELETE",url,"lab-a-editor")).status_code,403)
        self.assertEqual((await self.request("DELETE",url,"lab-b-manager")).status_code,404)
        self.assertEqual((await self.request("DELETE",url,"lab-a-manager")).status_code,204)
        self.assertEqual((await self.request("GET",url,"lab-a-manager")).status_code,404)
    async def test_retrieval_acl_first(self):
        a=await self.doc(text="palabra comun");await self.doc("lab-b-editor",text="palabra comun");await self.doc(purpose="hr",text="palabra comun")
        r=await self.request("POST","/retrieve","lab-a-reader",json={"purpose":"operations","query":"palabra"})
        self.assertEqual([x["id"] for x in r.json()],[a["id"]])
        r=await self.request("POST","/retrieve","lab-a-reader",json={"purpose":"hr","query":"palabra"})
        self.assertEqual(r.json(),[])
    async def test_retrieval_suppressed(self):
        d=await self.doc();await self.request("DELETE","/docs/"+d["id"],"lab-a-manager")
        r=await self.request("POST","/retrieve","lab-a-manager",json={"purpose":"operations","query":"ficticio"})
        self.assertEqual(r.json(),[])
    async def test_audit_chain_and_tamper(self):
        await self.doc();self.assertGreater(audit_check(self.db,self.s.keys)["lab-a"]["seq"],0)
        with self.db.tx(True) as c: c.execute("UPDATE audit SET event='changed' WHERE tenant='lab-a' AND seq=1")
        with self.assertRaises(ValueError): audit_check(self.db,self.s.keys)
    async def test_metrics_no_ids(self):
        d=await self.doc();r=await self.client.get("/metrics")
        self.assertIn("lab32_http_requests_total",r.text);self.assertNotIn(d["id"],r.text);self.assertNotIn("lab-a",r.text)
    async def test_security_headers(self):
        r=await self.client.get("/live")
        self.assertEqual(r.headers["cache-control"],"no-store");self.assertEqual(r.headers["x-content-type-options"],"nosniff")
    async def test_restore_quarantine(self):
        d=await self.doc();root=Path(self.d.name); archive=root/"copy.enc"
        backup(self.db,self.s.keys,archive)
        await self.request("DELETE","/docs/"+d["id"],"lab-a-manager")
        candidate=root/"candidate.db"
        result=restore_candidate(archive,candidate,ledger_export(self.db,self.s.keys),self.s.keys)
        self.assertEqual(result["state"],"RESTORE_PENDING")
        restored=Database(sqlite_path=candidate)
        with restored.tx() as c:
            self.assertEqual(c.one("SELECT deleted FROM docs WHERE id=?",(d["id"],))["deleted"],1)
            self.assertEqual(c.one("SELECT count(*) AS n FROM sessions WHERE revoked=0")["n"],0)
        s=Service(restored,self.s.keys,self.clock)
        with self.assertRaises(Rechazo) as ctx:s.me(await self.token("lab-a-editor"))
        self.assertEqual(ctx.exception.status,503)
    async def test_backup_tamper(self):
        root=Path(self.d.name); archive=root/"copy.enc"
        backup(self.db,self.s.keys,archive)
        data=bytearray(archive.read_bytes());data[-1]^=1;archive.write_bytes(data)
        candidate=root/"candidate.db"
        with self.assertRaises(InvalidTag): restore_candidate(archive,candidate,ledger_export(self.db,self.s.keys),self.s.keys)
        self.assertFalse(candidate.exists())
    async def test_ledger_tamper(self):
        root=Path(self.d.name); archive=root/"copy.enc"; backup(self.db,self.s.keys,archive)
        ledger=json.loads(ledger_export(self.db,self.s.keys));ledger["mac"]="0"*64
        with self.assertRaises(ValueError):restore_candidate(archive,root/"candidate.db",json.dumps(ledger).encode(),self.s.keys)
    async def test_restore_never_overwrite(self):
        root=Path(self.d.name); archive=root/"copy.enc";backup(self.db,self.s.keys,archive)
        with self.assertRaises(FileExistsError):restore_candidate(archive,self.path,ledger_export(self.db,self.s.keys),self.s.keys)
    async def test_rollback_version_fault(self):
        d=await self.doc()
        original=self.s.put_version
        def fail(*args): raise RuntimeError("synthetic fail")
        self.s.put_version=fail
        r=await self.request("PUT","/docs/"+d["id"],"lab-a-editor",json={"expected_version":1,"text":"new"})
        self.s.put_version=original;self.assertEqual(r.status_code,500)
        with self.db.tx() as c:
            self.assertEqual(c.one("SELECT version FROM docs")["version"],1)
            self.assertEqual(c.one("SELECT count(*) AS n FROM versions")["n"],1)

class Crypto(unittest.TestCase):
    def test_scrypt(self):
        p=password_hash("ficticio");self.assertTrue(password_ok("ficticio",p));self.assertFalse(password_ok("otro",p))
        self.assertNotEqual(p,password_hash("ficticio"))
    def test_aad_binding(self):
        keys=new_keyring();kid,nonce,ct=encrypt(keys,"A","D",1,b"lab")
        self.assertEqual(decrypt(keys,"A","D",1,kid,nonce,ct),b"lab")
        for tenant,doc,v in [("B","D",1),("A","E",1),("A","D",2)]:
            with self.subTest(tenant=tenant,doc=doc,v=v),self.assertRaises(InvalidTag):
                decrypt(keys,tenant,doc,v,kid,nonce,ct)
    def test_nonce_fresh(self):
        k=new_keyring();_,a,x=encrypt(k,"A","D",1,b"same");_,b,y=encrypt(k,"A","D",1,b"same")
        self.assertNotEqual(a,b);self.assertNotEqual(x,y)
    def test_seal_context(self):
        k=new_keyring()["backup"];b=seal(k,"a",b"lab")
        self.assertEqual(unseal(k,"a",b),b"lab")
        with self.assertRaises(InvalidTag):unseal(k,"b",b)
    def test_key_separation(self):
        k=new_keyring();k["audit"]=k["backup"]
        with self.assertRaises(ValueError):validate_keyring(k)
    def test_private_exclusive(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"fixture";write_private(p,b"first")
            with self.assertRaises(FileExistsError):write_private(p,b"second")
            self.assertEqual(p.read_bytes(),b"first")
if __name__=="__main__":unittest.main()
