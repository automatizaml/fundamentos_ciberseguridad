"""TLS real usando socket reservado 127.0.0.1:0. Sin tráfico externo."""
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
from app.cli import setup,credentials_path
from app.crypto import load_keyring
from app.db import Database
from app.service import Service
from app.tls_lab import generate

class Loopback(unittest.TestCase):
    def test_tls_verified_api(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/"lab";setup(root); tls=Path(d)/"tls";generate(tls)
            records=json.loads(credentials_path(root).read_text())
            rec=next(r for r in records if r["login"]=="lab-a-editor")
            app=create_app(Service(Database(sqlite_path=root/"lab.db"),load_keyring(root/"keys.json")))
            sock=socket.socket();sock.bind(("127.0.0.1",0));port=sock.getsockname()[1]
            cfg=uvicorn.Config(app,host="127.0.0.1",port=port,ssl_keyfile=str(tls/"server-key.pem"),
                               ssl_certfile=str(tls/"server.pem"),access_log=False,log_level="critical")
            server=uvicorn.Server(cfg)
            thread=threading.Thread(target=server.run,kwargs={"sockets":[sock]},daemon=True)
            thread.start()
            try:
                for _ in range(100):
                    if server.started:break
                    time.sleep(.05)
                self.assertTrue(server.started)
                url=f"https://127.0.0.1:{port}"
                context=ssl.create_default_context(cafile=str(tls/"ca.pem"))
                with httpx.Client(base_url=url,verify=context,trust_env=False,timeout=5) as c:
                    self.assertEqual(c.get("/ready").status_code,200)
                    token=c.post("/login",json={"login":rec["login"],"password":rec["password"]}).json()["access_token"]
                    h={"Authorization":"Bearer "+token}
                    r=c.post("/docs",headers=h,json={"purpose":"operations","text":"documento TLS ficticio"})
                    self.assertEqual(r.status_code,201)
                    self.assertEqual(c.get("/docs/"+r.json()["id"],headers=h).json()["text"],"documento TLS ficticio")
                    self.assertEqual(c.post("/logout",headers=h,json={}).status_code,204)
                    self.assertEqual(c.get("/me",headers=h).status_code,401)
                with httpx.Client(base_url=url,trust_env=False,timeout=5) as c:
                    with self.assertRaises(httpx.ConnectError): c.get("/ready")
            finally:
                server.should_exit=True;thread.join(10);sock.close()
                self.assertFalse(thread.is_alive())
if __name__=="__main__": unittest.main()
