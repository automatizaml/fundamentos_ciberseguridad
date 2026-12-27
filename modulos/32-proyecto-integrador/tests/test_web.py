"""Contrato de navegador: sesión aislada, CSRF, RBAC e integración real SQLite."""
import tempfile
import unittest
from pathlib import Path
import httpx
from app.api import create_app
from app.crypto import new_keyring
from app.db import Database, init_sqlite
from app.service import Service, seed
from app.web import COOKIE, restore_drill

ORIGIN="https://127.0.0.1:9443"
HEADERS={"Origin":ORIGIN,"X-Lab32-Request":"1"}

class BrowserContract(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        path=Path(self.tmp.name)/"lab.db"; init_sqlite(path)
        self.db=Database(sqlite_path=path)
        self.records={x["login"]:x["password"] for x in seed(self.db)}
        self.s=Service(self.db,new_keyring())
        self.app=create_app(self.s)
        self.clients=[]
    async def asyncTearDown(self):
        for c in self.clients: await c.aclose()
        self.tmp.cleanup()
    def client(self):
        c=httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app,raise_app_exceptions=False),base_url=ORIGIN,headers={"X-Lab32-Request":"1"})
        self.clients.append(c); return c
    async def login(self,who):
        c=self.client()
        r=await c.post("/ui/api/login",json={"login":who,"password":self.records[who]},headers=HEADERS)
        self.assertEqual(r.status_code,200,r.text)
        self.assertNotIn("access_token",r.json())
        return c,r
    async def create(self,c,purpose="operations"):
        r=await c.post("/ui/api/docs",headers=HEADERS,json={"purpose":purpose,"text":"ficticio alfa beta <script>alert(1)</script>"})
        self.assertEqual(r.status_code,201,r.text)
        return r.json()
    async def test_csp_and_assets(self):
        c=self.client()
        r=await c.get("/")
        self.assertIn("script-src 'self'",r.headers["content-security-policy"])
        self.assertNotIn("unsafe-inline",r.headers["content-security-policy"])
        self.assertEqual(r.status_code,200)
        for asset in ("style.css","app.js"):
            r=await c.get("/ui/assets/"+asset); self.assertEqual(r.status_code,200)
        self.assertEqual((await c.get("/ui/assets/keys.json")).status_code,404)
        self.assertIn("default-src 'none'",(await c.get("/ready")).headers["content-security-policy"])
    async def test_cookie_and_separation(self):
        c,r=await self.login("lab-a-reader")
        cookie=r.headers["set-cookie"].lower()
        for attr in ("__host-lab32=", "httponly","secure","samesite=strict","path=/","max-age=900"):
            self.assertIn(attr,cookie)
        self.assertNotIn("domain=",cookie)
        self.assertEqual((await c.get("/me")).status_code,401)
        bearer=c.cookies.get(COOKIE)
        self.assertEqual((await c.get("/ui/api/me",headers={"Authorization":"Bearer "+bearer})).status_code,401)
        self.assertEqual((await self.client().get("/ui/api/me")).status_code,401)
        dup=await self.client().get("/ui/api/me",headers={"Cookie":f"{COOKIE}={bearer}; {COOKIE}={bearer}"})
        self.assertEqual(dup.status_code,401)
        self.assertEqual((await c.get("/ui/api/me")).status_code,200)
    async def test_csrf_login_logout_and_mutations(self):
        c=self.client()
        body={"login":"lab-a-manager","password":self.records["lab-a-manager"]}
        for headers in ({},{"Origin":"https://evil.invalid","X-Lab32-Request":"1"},
                        [("Origin",ORIGIN),("Origin",ORIGIN),("X-Lab32-Request","1")]):
            self.assertEqual((await c.post("/ui/api/login",json=body,headers=headers)).status_code,403)
        noheader=httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app),base_url=ORIGIN)
        self.clients.append(noheader)
        self.assertEqual((await noheader.post("/ui/api/login",json=body,headers={"Origin":ORIGIN})).status_code,403)
        c,_=await self.login("lab-a-manager")
        d=await self.create(c)
        self.assertEqual((await c.post("/ui/api/logout",json={})).status_code,403)
        self.assertEqual((await c.delete("/ui/api/docs/"+d["id"],headers={"Origin":"https://evil.invalid","X-Lab32-Request":"1"})).status_code,403)
        self.assertEqual((await c.get("/ui/api/docs/"+d["id"])).status_code,200)
        self.assertEqual((await c.post("/ui/api/logout",headers=HEADERS,json={})).status_code,204)
        self.assertEqual((await c.get("/ui/api/me")).status_code,401)
    async def test_tenant_acl_and_readonly_users(self):
        a,_=await self.login("lab-a-editor"); b,_=await self.login("lab-b-manager"); r,_=await self.login("lab-a-reader")
        d=await self.create(a,"hr")
        for c in (b,r):
            self.assertEqual((await c.get("/ui/api/docs/"+d["id"])).status_code,404)
            self.assertEqual((await c.get("/ui/api/docs?purpose=hr")).json(),[])
            self.assertEqual((await c.get("/ui/api/overview")).json()["documents"],{})
        self.assertEqual((await r.post("/ui/api/docs",headers=HEADERS,json={"purpose":"operations","text":"ficticio"})).status_code,403)
        self.assertEqual(len((await r.get("/ui/api/users")).json()["users"]),1)
        self.assertEqual(len((await b.get("/ui/api/users")).json()["users"]),3)
        self.assertNotIn("password",(await b.get("/ui/api/users")).text)
        self.assertEqual((await r.get("/ui/api/audit/check")).status_code,403)
        self.assertEqual((await r.post("/ui/api/drills/restore",headers=HEADERS,json={})).status_code,403)
        self.assertEqual((await b.get("/ui/api/audit/check")).json()["status"],"valid")
    async def test_version_intent_search_and_suppression(self):
        c,_=await self.login("lab-a-manager")
        d=await self.create(c); doc="/ui/api/docs/"+d["id"]
        result=await c.get(doc); self.assertIn("<script>",result.json()["text"])
        upd=await c.put(doc,headers=HEADERS,json={"expected_version":1,"text":"ficticio alfa"})
        self.assertEqual(upd.status_code,200)
        self.assertEqual((await c.put(doc,headers=HEADERS,json={"expected_version":1,"text":"viejo"})).status_code,409)
        body={"version":2,"digest":upd.json()["digest"],"idempotency_key":"example-123","confirm":True}
        first=await c.post(doc+"/intent",headers=HEADERS,json=body)
        second=await c.post(doc+"/intent",headers=HEADERS,json=body)
        self.assertEqual(first.status_code,200); self.assertTrue(second.json()["replayed"])
        self.assertEqual(first.json()["intent_id"],second.json()["intent_id"])
        self.assertEqual(len((await c.get("/ui/api/intents")).json()),1)
        hits=await c.post("/ui/api/retrieve",headers=HEADERS,json={"purpose":"operations","query":"alfa"})
        self.assertEqual(hits.json()[0]["id"],d["id"])
        self.assertEqual((await c.delete(doc,headers=HEADERS)).status_code,204)
        self.assertEqual((await c.get(doc)).status_code,404)
        self.assertEqual((await c.get("/ui/api/audit/check")).json()["status"],"valid")
    async def test_restore_drill_uses_isolated_db(self):
        c,_=await self.login("lab-a-manager"); await self.create(c)
        before=(await c.get("/ui/api/overview")).json()
        r=await c.post("/ui/api/drills/restore",headers=HEADERS,json={})
        self.assertEqual(r.status_code,200,r.text)
        self.assertTrue(r.json()["ok"]);self.assertEqual(len(r.json()["checks"]),5)
        after=(await c.get("/ui/api/overview")).json()
        self.assertEqual(before,after)
        self.assertEqual((await c.post("/ui/api/drills/restore",headers=HEADERS,json={})).status_code,429)
