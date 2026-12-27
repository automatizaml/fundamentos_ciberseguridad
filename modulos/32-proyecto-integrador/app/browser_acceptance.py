"""Chromium real: sólo el fixture HTTPS preparado por Stage, lectura y logout."""
import base64
import hashlib
import json
from urllib.parse import urlsplit
from cryptography import x509
from cryptography.hazmat.primitives import serialization
from .agent_client import private_read
from .cli import credentials_path
from .staging_local import client,require

BASE="https://127.0.0.1:8443"

def spki(path):
    cert=x509.load_pem_x509_certificate(private_read(path,32768))
    der=cert.public_key().public_bytes(serialization.Encoding.DER,serialization.PublicFormat.SubjectPublicKeyInfo)
    return base64.b64encode(hashlib.sha256(der).digest()).decode()

def run(root):
    from playwright.sync_api import sync_playwright,expect
    creds={x["login"]:x["password"] for x in json.loads(private_read(credentials_path(root/"instance"),32768))}
    # Independently validate the real TLS chain before the browser's per-key exception.
    with client(BASE,root/"tls/ca.pem") as c:require(c.get("/ready").status_code==200,"TLS_PREFLIGHT")
    checks=[];errors=[];external=[]
    def check(ok,code):
        require(ok,code);checks.append(code)
    with sync_playwright() as p:
        with p.chromium.launch(args=["--ignore-certificate-errors-spki-list="+spki(root/"tls/server.pem"),"--disable-background-networking"]) as browser:
            ctx=browser.new_context(viewport={"width":1440,"height":900},service_workers="block")
            page=ctx.new_page();page.set_default_timeout(12000)
            def route(r):
                u=urlsplit(r.request.url)
                if (u.scheme,u.hostname,u.port)==("https","127.0.0.1",8443):r.continue_()
                else:external.append(True);r.abort()
            ctx.route("**/*",route)
            page.on("pageerror",lambda _:errors.append(True))
            def login(name):
                page.get_by_label("Usuario",exact=True).fill(name)
                page.get_by_label("Contraseña",exact=True).fill(creds[name])
                page.get_by_role("button",name="Ingresar al laboratorio").click()
                expect(page.get_by_role("heading",name="Panel general")).to_be_visible()
            def nav(name):
                page.get_by_role("button",name=name,exact=True).click()
                expect(page.get_by_role("heading",name=name,exact=True,level=1)).to_be_visible()
            def logout():
                page.get_by_role("button",name="Cerrar sesión").click()
                expect(page.get_by_role("heading",name="Inicia sesión")).to_be_visible()
            page.goto(BASE+"/",wait_until="domcontentloaded")
            login("lab-a-manager")
            cookie=next((x for x in ctx.cookies() if x["name"]=="__Host-lab32"),None)
            check(bool(cookie and cookie["secure"] and cookie["httpOnly"] and cookie["sameSite"]=="Strict"),"COOKIE_FLAGS")
            check(not page.evaluate("document.cookie.includes('__Host-lab32')"),"COOKIE_NOT_SCRIPT_VISIBLE")
            nav("Explorador SIEM")
            row=page.get_by_role("row").filter(has_text="Autenticación Linux fallida").first
            expect(row).to_be_visible()
            row.get_by_role("button",name="Ver",exact=True).click()
            expect(page.get_by_text("Integridad local verificada",exact=False)).to_be_visible()
            checks.append("SIEM_EVENT_HMAC_RENDERED")
            nav("Centro SOC")
            expect(page.get_by_role("row").filter(has_text="Ráfaga de fallos de autenticación").first).to_be_visible()
            checks.append("SOC_CASE_RENDERED")
            nav("Panel general")
            page.set_viewport_size({"width":390,"height":844})
            check(page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"),"MOBILE_NO_PAGE_OVERFLOW")
            page.set_viewport_size({"width":1440,"height":900})
            logout()
            login("lab-b-reader")
            nav("Explorador SIEM")
            expect(page.get_by_role("heading",name="Acceso restringido")).to_be_visible()
            checks.append("READER_RESTRICTED")
            logout()
            check(not errors,"NO_JS_ERRORS")
            check(not external,"NO_EXTERNAL_PAGE_REQUESTS")
            ctx.close()
            return {"scope":"chromium_playwright_https_fixture","checks":checks,"count":len(checks),"browser_version":browser.version,
                    "visual_render":True,"screenshots_persisted":False}
