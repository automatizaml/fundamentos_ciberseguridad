"""Contrato visual reproducible: Chromium, TLS loopback y eventos sintéticos reales."""
import argparse
import json
import os
import socket
import tempfile
import threading
import time
from pathlib import Path
from urllib.parse import urlsplit
import httpx
import uvicorn
from .agent_client import private_read
from .api import create_app
from .assets import Assets
from .archive_tiers import require
from .browser_acceptance import spki
from .cli import setup,credentials_path
from .crypto import load_keyring
from .db import Database
from .history import History,drain
from .history_schema import install_sqlite
from .history_store import prepare_storage
from .service import Service
from .siem import Siem
from .siem_model import scenario
from .tls_lab import generate

def run(executable=None,resilience=False):
    from playwright.sync_api import sync_playwright,expect
    with tempfile.TemporaryDirectory(prefix="history-browser-") as tmp:
        root=Path(tmp)/"instance";setup(root);tls=Path(tmp)/"tls";generate(tls)
        db=Database(sqlite_path=root/"lab.db");install_sqlite(db);storage=prepare_storage(root)
        clock=[int(time.time())-1200];s=Service(db,load_keyring(root/"keys.json"),clock=lambda:clock[0])
        if resilience:
            # Browser contract uses actual local files + explicit synthetic metadata;
            # S3 protocol is validated independently by the native jobs.
            from .custody import ReplicaStore
            from .custody_binding import bind_sqlite
            from .history_store import Store
            from .history_keys import advance_sqlite
            from .crypto import sha
            class BrowserDisk(Store):
                def observe(self,t,b):
                    blob=self.get(t,b)
                    return blob,{"version_id":"browser-fixture","retain_until":int(time.time())+86400,"sha256":sha(blob),"bytes":len(blob)}
            dirs=[root/"replica-a",root/"replica-b"]
            for path in dirs:path.mkdir(mode=0o700)
            rep=ReplicaStore("a"*32,*[BrowserDisk(path) for path in dirs],write=True)
            bind_sqlite(db,rep.binding)
            key=advance_sqlite(db,root,s.keys["audit"],[*s.keys["data"].values(),s.keys["backup"],s.keys["ledger"],s.keys["limiter"]])
            storage=(rep,key)
        creds={x["login"]:x["password"] for x in json.loads(private_read(credentials_path(root),32768))}
        tok=s.login("lab-a-manager",creds["lab-a-manager"])["access_token"]
        asset=Assets(s).create(tok,"historical-browser")
        siem=Siem(s);siem.ingest(asset["agent_token"],scenario(1,clock[0],"normal"));siem.tick(tok);clock[0]+=901
        # The previous token expires after 900 s. Renew the fixture session, not the policy.
        tok=s.login("lab-a-manager",creds["lab-a-manager"])["access_token"]
        sock=socket.socket();sock.bind(("127.0.0.1",0));port=sock.getsockname()[1];url=f"https://127.0.0.1:{port}"
        server=uvicorn.Server(uvicorn.Config(create_app(s,web_origins={url},history_storage=storage),host="127.0.0.1",port=port,
                    ssl_keyfile=str(tls/"server-key.pem"),ssl_certfile=str(tls/"server.pem"),access_log=False,log_level="critical"))
        thread=threading.Thread(target=server.run,kwargs={"sockets":[sock]},daemon=True);thread.start()
        try:
            with httpx.Client(verify=str(tls/"ca.pem"),trust_env=False,timeout=2) as client:
                for _ in range(100):
                    try:
                        if client.get(url+"/ready").status_code==200:break
                    except httpx.HTTPError:time.sleep(.1)
                else:raise ValueError("TLS readiness")
            errors=[];external=[]
            with sync_playwright() as p, p.chromium.launch(executable_path=executable,args=["--ignore-certificate-errors-spki-list="+spki(tls/"server.pem"),"--disable-background-networking"]) as browser:
                ctx=browser.new_context(viewport={"width":1440,"height":900},service_workers="block")
                page=ctx.new_page();page.set_default_timeout(12000)
                def route(r):
                    u=urlsplit(r.request.url)
                    if (u.scheme,u.hostname,u.port)==("https","127.0.0.1",port):r.continue_()
                    else:external.append(True);r.abort()
                ctx.route("**/*",route);page.on("pageerror",lambda _:errors.append(True))
                page.on("dialog",lambda d:d.accept())
                def login(name):
                    page.get_by_label("Usuario",exact=True).fill(name);page.get_by_label("Contraseña",exact=True).fill(creds[name])
                    page.get_by_role("button",name="Ingresar al laboratorio").click()
                    expect(page.get_by_role("heading",name="Panel general")).to_be_visible()
                    page.get_by_role("button",name="Explorador SIEM",exact=True).click()
                page.goto(url);login("lab-a-manager");print("BROWSER_MANAGER_LOGIN",flush=True)
                expect(page.get_by_role("heading",name="Historial continuo")).to_be_visible()
                page.get_by_label("Retención caliente en segundos").fill("900")
                page.get_by_label("Límite caliente").fill("128")
                page.get_by_role("button",name="Activar archivo").click()
                expect(page.get_by_role("button",name="Actualizar política")).to_be_visible();print("BROWSER_POLICY",flush=True)
                siem.tick(tok)
                page.get_by_role("button",name="Actualizar estado",exact=True).click()
                expect(page.get_by_text("Pendiente de sellado",exact=True)).to_have_count(3);print("BROWSER_PENDING",flush=True)
                drain(s,"lab-a",*storage)
                page.get_by_role("button",name="Actualizar estado",exact=True).click()
                expect(page.get_by_text("Archivo confirmado",exact=True)).to_have_count(3);print("BROWSER_ARCHIVED",flush=True)
                if resilience:
                    expect(page.get_by_text("Generación criptográfica",exact=True)).to_be_visible()
                    page.get_by_role("button",name="Comprobar resiliencia").click()
                    expect(page.get_by_text("Observados sin incidencias",exact=False)).to_be_visible()
                    expect(page.get_by_text("1 de 1 lotes",exact=False)).to_be_visible()
                    print("BROWSER_RESILIENCE",flush=True)
                page.get_by_label("Fuente histórica").select_option("collector")
                page.get_by_role("button",name="Buscar histórico").click()
                expect(page.get_by_text("Archivo confirmado",exact=True)).to_have_count(1);print("BROWSER_FILTER",flush=True)
                page.set_viewport_size({"width":390,"height":844})
                fit=page.evaluate("document.documentElement.scrollWidth <= innerWidth+1")
                if not fit:
                    print("BROWSER_OVERFLOW_DIMENSIONS",page.evaluate("({page:document.documentElement.scrollWidth,viewport:innerWidth,health:document.querySelector('.resilience-panel')?.getBoundingClientRect().width})"),flush=True)
                require(fit,"MOBILE_OVERFLOW");print("BROWSER_MOBILE",flush=True)
                page.get_by_role("button",name="Cerrar sesión").click()
                login("lab-b-reader")
                expect(page.get_by_role("heading",name="Acceso restringido")).to_be_visible()
                require(not errors and not external,"BROWSER_BOUNDARY")
                return {"browser":browser.version,"policy":True,"pending":3,"archived":3,"filter":1,"reader_restricted":True,
                        "resilience_panel_contract":resilience,"mobile_no_page_overflow":True,"js_errors":len(errors),"external_requests":len(external)}
        finally:
            server.should_exit=True;thread.join(10);sock.close()
            require(not thread.is_alive(),"SERVER_STOP")

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--authorized-disposable-linux-vm",action="store_true");p.add_argument("--chromium");p.add_argument("--resilience",action="store_true")
    a=p.parse_args()
    if os.getuid()==0 or not a.authorized_disposable_linux_vm:p.error("VM propia autorizada sin privilegios")
    try:print(json.dumps(run(a.chromium,a.resilience),sort_keys=True));return 0
    except Exception as e:print("HOLD_HISTORY_BROWSER: "+type(e).__name__);return 1
if __name__=="__main__":raise SystemExit(main())
