"""HTTPS de navegador a nivel HTTP, no renderizado ni ejecución JavaScript."""
import json
import socket
import ssl
import tempfile
import threading
import time
import unittest
from pathlib import Path
import httpx
import uvicorn
from app.api import create_app
from app.cli import setup, credentials_path
from app.crypto import load_keyring
from app.db import Database
from app.service import Service
from app.tls_lab import generate

class WebTLS(unittest.TestCase):
    def test_frontend_https_cookie_and_contract(self):
        self.run_tls(False)
    def test_web_acceptance_probe(self):
        self.run_tls(True)
    def test_mfa_real_https(self):
        self.run_tls("mfa")
    def test_agent_real_https(self):
        self.run_tls("agent")
    def test_soc_real_https(self):
        self.run_tls("soc")
    def test_siem_real_https(self):
        self.run_tls("siem")
    def test_local_logs_real_https(self):
        self.run_tls("local_logs")
    def test_autonomous_worker_https(self):
        self.run_tls("worker")
    def run_tls(self,probe):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/"lab"; setup(root); tls=Path(d)/"tls"; generate(tls)
            rec=next(r for r in json.loads(credentials_path(root).read_text()) if r["login"]=="lab-a-manager")
            sock=socket.socket(); sock.bind(("127.0.0.1",0)); port=sock.getsockname()[1]
            url=f"https://127.0.0.1:{port}"
            app=create_app(Service(Database(sqlite_path=root/"lab.db"),load_keyring(root/"keys.json")),web_origins={url})
            cfg=uvicorn.Config(app,host="127.0.0.1",port=port,ssl_keyfile=str(tls/"server-key.pem"),
                ssl_certfile=str(tls/"server.pem"),access_log=False,log_level="critical")
            server=uvicorn.Server(cfg)
            thread=threading.Thread(target=server.run,kwargs={"sockets":[sock]},daemon=True);thread.start()
            try:
                for _ in range(100):
                    if server.started: break
                    time.sleep(.05)
                self.assertTrue(server.started)
                ctx=ssl.create_default_context(cafile=str(tls/"ca.pem"))
                if probe=="worker":
                    from app.agent_logs import run
                    from app.app_log import emit
                    from app.siem_worker import serve
                    root2=Path(d)/"worker-spool";root2.mkdir(mode=0o700)
                    state=Path(d)/"worker-state";state.mkdir(mode=0o700)
                    with httpx.Client(base_url=url,verify=ctx,trust_env=False,timeout=5,headers={"Origin":url,"X-Lab32-Request":"1"}) as c:
                        self.assertEqual(c.post("/ui/api/login",json={k:rec[k] for k in ("login","password")}).status_code,200)
                        item=c.post("/ui/api/assets",json={"label":"autonomous-fixture"}).json()
                        for _ in range(5):emit(root2,"auth_failure")
                        with httpx.Client(base_url=url,verify=ctx,trust_env=False,timeout=5,follow_redirects=False) as agent:
                            self.assertEqual(run(agent,item["agent_token"],state,root2,("application.jsonl",))["seen"],5)
                        self.assertEqual(c.get("/ui/api/siem/events").json()["events"],[])
                        # Separate Service object and DB connections; no manual processing endpoint.
                        svc=Service(Database(sqlite_path=root/"lab.db"),load_keyring(root/"keys.json"))
                        stop=threading.Event();reports=[]
                        runner=threading.Thread(target=serve,args=(svc,stop,reports.append),kwargs={"poll":.1},daemon=True)
                        runner.start()
                        try:
                            for _ in range(60):
                                data=c.get("/ui/api/siem").json()
                                if data["retained"]==6:break
                                time.sleep(.1)
                            self.assertEqual(data["retained"],6)
                            self.assertEqual(data["worker"]["state"],"recent")
                            self.assertEqual(data["collectors"][0]["state"],"declared_drained")
                            self.assertEqual(data["collectors"][0]["sources"][0]["seen"],5)
                            self.assertEqual(data["cases"],1)
                        finally:stop.set();runner.join(5)
                        self.assertFalse(runner.is_alive())
                    return
                if probe=="local_logs":
                    from app.agent_logs import run
                    from app.app_log import emit
                    inputs=Path(d)/"exports";inputs.mkdir(mode=0o700)
                    state=Path(d)/"local-state";state.mkdir(mode=0o700)
                    with httpx.Client(base_url=url,verify=ctx,trust_env=False,timeout=5,headers={"Origin":url,"X-Lab32-Request":"1"}) as c:
                        self.assertEqual(c.post("/ui/api/login",json={k:rec[k] for k in ("login","password")}).status_code,200)
                        item=c.post("/ui/api/assets",json={"label":"real-https-local-logs"}).json()
                        # Actual local API response triggers minimal app writer; no external attempt.
                        anonymous=httpx.Client(base_url=url,verify=ctx,trust_env=False,timeout=5,headers={"Origin":url,"X-Lab32-Request":"1"})
                        with anonymous:
                            r=anonymous.get("/ui/api/siem/events")
                            self.assertEqual(r.status_code,401)
                            emit(inputs,"access_denied")
                        with httpx.Client(base_url=url,verify=ctx,trust_env=False,follow_redirects=False,timeout=5) as agent:
                            ack=run(agent,item["agent_token"],state,inputs,("application.jsonl",))
                        self.assertEqual(ack["seen"],1)
                        self.assertEqual(c.post("/ui/api/siem/process",json={}).json()["events"],2)
                        result=c.get("/ui/api/siem/events?mode=local_vm&source=application").json()["events"]
                        self.assertEqual(len(result),1);self.assertEqual(result[0]["mode"],"local_vm")
                        self.assertEqual(result[0]["code"],"application_access_denied")
                        self.assertEqual(c.get("/ui/api/siem/events?mode=synthetic").json()["events"],[])
                    return
                if probe=="siem":
                    from app.agent_client import run_once
                    from app.siem_model import Batch,scenario
                    agent_dir=Path(d)/"siem-agent";agent_dir.mkdir(mode=0o700)
                    with httpx.Client(base_url=url,verify=ctx,trust_env=False,timeout=5,headers={"Origin":url,"X-Lab32-Request":"1"}) as c:
                        self.assertEqual(c.post("/ui/api/login",json={k:rec[k] for k in ("login","password")}).status_code,200)
                        r=c.post("/ui/api/assets",json={"label":"siem-tls-fixture"});self.assertEqual(r.status_code,201);item=r.json()
                        with httpx.Client(base_url=url,verify=ctx,trust_env=False,timeout=5,follow_redirects=False) as agent:
                            self.assertEqual(run_once(agent,item["agent_token"],agent_dir/"events.json",lambda seq,now:scenario(seq,now,"auth_burst"),model=Batch)["sequence"],1)
                        self.assertEqual(c.get("/ui/api/siem/events").json()["events"],[])
                        tick=c.post("/ui/api/siem/process",json={});self.assertEqual(tick.status_code,200);self.assertEqual(tick.json()["events"],4)
                        records=c.get("/ui/api/siem/events?source=linux").json()["events"]
                        self.assertEqual(len(records),1);self.assertEqual(records[0]["code"],"linux_auth_failure")
                        self.assertEqual(c.get("/ui/api/siem/events/"+str(records[0]["event_no"])).json()["integrity"],"verified_local")
                        self.assertEqual(len(c.get("/ui/api/soc").json()["cases"]),2)
                    return
                if probe=="soc":
                    from app.agent_client import run_once
                    from app.agent_collect import synthetic
                    agent_dir=Path(d)/"soc-agent";agent_dir.mkdir(mode=0o700)
                    with httpx.Client(base_url=url,verify=ctx,trust_env=False,timeout=5,headers={"Origin":url,"X-Lab32-Request":"1"}) as c:
                        self.assertEqual(c.post("/ui/api/login",json={k:rec[k] for k in ("login","password")}).status_code,200)
                        r=c.post("/ui/api/assets",json={"label":"soc-tls-fixture"});self.assertEqual(r.status_code,201);item=r.json()
                        with httpx.Client(base_url=url,verify=ctx,trust_env=False,timeout=5,follow_redirects=False) as agent:
                            self.assertEqual(run_once(agent,item["agent_token"],agent_dir/"state.json",lambda seq,now:synthetic(seq,now).model_copy(update={"disk_used_pct":97}))["sequence"],1)
                        data=c.get("/ui/api/soc").json();case=data["cases"][0]
                        self.assertEqual(case["peak"],"critical")
                        detail=c.get("/ui/api/soc/"+case["id"]).json()
                        self.assertEqual(detail["integrity"],"verified_local")
                        ack=c.post("/ui/api/soc/"+case["id"]+"/transition",json={"expected_revision":case["revision"],"workflow":"acknowledged"})
                        self.assertEqual(ack.status_code,200)
                    return
                if probe=="agent":
                    from app.agent_client import run_once
                    agent_dir=Path(d)/"agent";agent_dir.mkdir(mode=0o700)
                    with httpx.Client(base_url=url,verify=ctx,trust_env=False,timeout=5,headers={"Origin":url,"X-Lab32-Request":"1"}) as c:
                        self.assertEqual(c.post("/ui/api/login",json={k:rec[k] for k in ("login","password")}).status_code,200)
                        r=c.post("/ui/api/assets",json={"label":"tls-fixture"});self.assertEqual(r.status_code,201)
                        item=r.json()
                        with httpx.Client(base_url=url,trust_env=False,timeout=5) as untrusted:
                            with self.assertRaises(httpx.ConnectError): untrusted.get("/")
                        with httpx.Client(base_url=url,verify=ctx,trust_env=False,timeout=5,follow_redirects=False) as agent:
                            self.assertEqual(run_once(agent,item["agent_token"],agent_dir/"state.json")["sequence"],1)
                        self.assertEqual(c.get("/ui/api/assets/"+item["id"]).json()["asset"]["state"],"reported")
                    return
                if probe=="mfa":
                    import base64
                    from app.mfa import totp
                    credentials={k:rec[k] for k in ("login","password")}
                    with httpx.Client(base_url=url,verify=ctx,trust_env=False,timeout=5,
                            headers={"Origin":url,"X-Lab32-Request":"1"}) as c:
                        self.assertEqual(c.post("/ui/api/login",json=credentials).status_code,200)
                        result=c.post("/ui/api/mfa/start",json={"password":rec["password"]})
                        self.assertEqual(result.status_code,200)
                        setup_data=result.json()
                        secret=base64.b32decode(setup_data["secret_base32"])
                        code=totp(secret,int(time.time()))
                        result=c.post("/ui/api/mfa/confirm",json={"enrollment":setup_data["enrollment"],"code":code})
                        self.assertEqual(result.status_code,200)
                        self.assertIn("no-store",result.headers["cache-control"])
                        codes=result.json()["recovery_codes"]
                        self.assertEqual(c.get("/ui/api/me").status_code,401)
                        self.assertEqual(c.post("/ui/api/login",json=credentials).status_code,401)
                        self.assertEqual(c.post("/ui/api/login",json={**credentials,"factor":codes[0]}).status_code,200)
                        self.assertEqual(c.get("/ui/api/mfa").json()["recovery_remaining"],7)
                        self.assertEqual(c.post("/ui/api/logout",json={}).status_code,204)
                        self.assertEqual(c.post("/ui/api/login",json={**credentials,"factor":codes[0]}).status_code,401)
                    return
                if probe:
                    from app.web_check import contract
                    records={r["login"]:r["password"] for r in json.loads(credentials_path(root).read_text())}
                    observed=contract(url,ctx,records)
                    self.assertEqual(observed["status"],"PASS_HTTP_FIXTURE")
                    self.assertGreaterEqual(observed["checks"],20)
                    return
                with httpx.Client(base_url=url,verify=ctx,trust_env=False,timeout=5,
                        headers={"Origin":url,"X-Lab32-Request":"1"}) as c:
                    html=c.get("/")
                    self.assertEqual(html.status_code,200)
                    self.assertIn("/ui/assets/app.js",html.text)
                    for name in ("style.css","app.js"):
                        self.assertEqual(c.get("/ui/assets/"+name).status_code,200)
                    res=c.post("/ui/api/login",json={k:rec[k] for k in ("login","password")})
                    self.assertEqual(res.status_code,200)
                    self.assertIn("HttpOnly",res.headers["set-cookie"])
                    self.assertIn("Secure",res.headers["set-cookie"])
                    self.assertEqual(c.get("/ui/api/me").json()["tenant"],"lab-a")
                    doc=c.post("/ui/api/docs",json={"purpose":"operations","text":"ficticio TLS"})
                    self.assertEqual(doc.status_code,201)
                    self.assertEqual(c.get("/ui/api/docs/"+doc.json()["id"]).json()["text"],"ficticio TLS")
                    self.assertEqual(c.get("/ui/api/overview").json()["documents"]["operations"],1)
                    user=c.post("/ui/api/users",json={"alias":"tlsfixture","role":"editor"})
                    self.assertEqual(user.status_code,201)
                    u=user.json()
                    with httpx.Client(base_url=url,verify=ctx,trust_env=False,timeout=5,
                            headers={"Origin":url,"X-Lab32-Request":"1"}) as editor:
                        self.assertEqual(editor.post("/ui/api/login",json={"login":u["login"],"password":u["initial_password"]}).status_code,200)
                        self.assertEqual(editor.get("/ui/api/settings").json()["schema_version"],8)
                        self.assertEqual(c.put("/ui/api/users/"+u["id"],json={"expected_revision":1,"role":"reader","enabled":True}).status_code,200)
                        self.assertEqual(editor.get("/ui/api/me").status_code,401)
                    self.assertEqual(c.get("/ui/api/audit/check").json()["status"],"valid")
                    self.assertEqual(c.post("/ui/api/logout",json={}).status_code,204)
                    self.assertEqual(c.get("/ui/api/me").status_code,401)
                with httpx.Client(base_url=url,trust_env=False,timeout=5) as c:
                    with self.assertRaises(httpx.ConnectError): c.get("/")
            finally:
                server.should_exit=True; thread.join(10); sock.close()
                self.assertFalse(thread.is_alive())
