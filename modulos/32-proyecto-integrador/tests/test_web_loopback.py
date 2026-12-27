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
                    self.assertEqual(c.get("/ui/api/audit/check").json()["status"],"valid")
                    self.assertEqual(c.post("/ui/api/logout",json={}).status_code,204)
                    self.assertEqual(c.get("/ui/api/me").status_code,401)
                with httpx.Client(base_url=url,trust_env=False,timeout=5) as c:
                    with self.assertRaises(httpx.ConnectError): c.get("/")
            finally:
                server.should_exit=True; thread.join(10); sock.close()
                self.assertFalse(thread.is_alive())
