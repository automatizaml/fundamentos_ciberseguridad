"""Pantalla de aula: misma procedencia, cookie separada de la API Bearer."""
import hmac
import re
import tempfile
import threading
import time
from pathlib import Path
from fastapi import Request, Query as Param
from pydantic import Field, StrictBool, StrictInt
from typing import Literal
from fastapi.responses import FileResponse, JSONResponse, Response
from .api import Login, Create, Update, Intent, Query, Strict, obj_id
from .identity import Identity
from .mfa import Mfa
from .assets import Assets
from .soc import Soc
from .siem import Siem
from .siem_model import Batch,BatchV2,Source,Code,Mode
from .soc_rules import Rules
from .telemetry import Telemetry
from .service import Service, Rechazo, seed, deny
from .crypto import new_keyring, mac
from .db import Database, init_sqlite
from .backup import backup, restore_candidate, ledger_export

ASSETS=Path(__file__).with_name("web_static")
COOKIE="__Host-lab32"
ORIGINS={"https://127.0.0.1:9443","https://localhost:9443",
         "https://127.0.0.1:8443","https://localhost:8443"}
DRILL_LOCK=threading.Lock()
last_drill=0.0

def token(r):
    if r.headers.getlist("x-lab32-request")!=["1"]: deny(403,"origin_denied")
    if r.headers.getlist("authorization"): deny(401,"invalid_session")
    # Rechazar cookie duplicada, no seleccionar arbitrariamente.
    values=[]
    for header in r.headers.getlist("cookie"):
        for part in header.split(";"):
            k,_,v=part.strip().partition("=")
            if k==COOKIE: values.append(v)
    if len(values)!=1 or not re.fullmatch(r"[A-Za-z0-9_-]{43}",values[0]):
        deny(401,"invalid_session")
    return values[0]

def csrf(r,origins=ORIGINS):
    if r.headers.getlist("origin") not in [[origin] for origin in origins] or r.headers.getlist("x-lab32-request")!=["1"]:
        deny(403,"origin_denied")
    if r.headers.getlist("authorization"): deny(401,"invalid_session")

def scoped(s,r,c,manager=False):
    a=s.actor(c,token(r))
    if manager and a["role"]!="manager": deny(403,"forbidden")
    return a

def audit_scope(a):
    return (a["tenant"], a["role"], a["uid"])

def restore_drill():
    """Sin conexión a la instancia activa: DB y claves efímeras, seis cuentas ficticias."""
    with tempfile.TemporaryDirectory() as work:
        root=Path(work); path=root/"isolated.db"; init_sqlite(path)
        db=Database(sqlite_path=path); records=seed(db); keys=new_keyring(); svc=Service(db,keys)
        credentials={r["login"]:r["password"] for r in records}
        t=svc.login("lab-a-manager",credentials["lab-a-manager"])["access_token"]
        other=svc.login("lab-b-manager",credentials["lab-b-manager"])["access_token"]
        doc=svc.create(t,"operations","Documento íntegramente sintético de ejercicio")
        try: svc.read(other,doc["id"])
        except Rechazo as e:
            distinct=e.status==404
        else: distinct=False
        archive=root/"backup.enc"; result=backup(db,keys,archive)
        svc.suppress(t,doc["id"])
        candidate=root/"candidate.db"
        restored=restore_candidate(archive,candidate,ledger_export(db,keys),keys)
        with Database(sqlite_path=candidate).tx() as c:
            suppressed=c.one("SELECT deleted FROM docs WHERE id=?",(doc["id"],))["deleted"]==1
            sessions=c.one("SELECT count(*) AS n FROM sessions WHERE revoked=0")["n"]==0
            quarantine=c.one("SELECT status FROM system_state WHERE id=1")["status"]=="RESTORE_PENDING"
        checks=[{"label":"Aislamiento entre tenants (404)","ok":distinct},
                {"label":"Backup cifrado creado y autenticado","ok":result["bytes"]>0},
                {"label":"Supresión posterior reaplicada","ok":suppressed},
                {"label":"Sesiones revocadas","ok":sessions},
                {"label":"Restauración en cuarentena","ok":quarantine and restored["state"]=="RESTORE_PENDING"}]
        return {"checks":checks,"ok":all(x["ok"] for x in checks),"bytes":result["bytes"],"scope":"synthetic"}

class CreateUser(Strict):
    alias:str=Field(pattern=r"^[a-z][a-z0-9-]{2,19}$")
    role:Literal["reader","editor"]
class UpdateUser(Strict):
    expected_revision:StrictInt=Field(ge=1,le=2_000_000_000)
    role:Literal["reader","editor"]
    enabled:StrictBool

class MfaStart(Strict):
    password:str=Field(min_length=1,max_length=128)
    factor:str|None=Field(default=None,pattern=r"^(?:[0-9]{6}|[a-f0-9]{32})$")
class MfaConfirm(Strict):
    enrollment:str=Field(pattern=r"^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$")
    code:str=Field(pattern=r"^[0-9]{6}$")
class MfaRotate(Strict):
    password:str=Field(min_length=1,max_length=128)
    factor:str=Field(pattern=r"^[0-9]{6}$")

class AssetCreate(Strict):
    label:str=Field(min_length=1,max_length=60)
class AssetRevision(Strict):
    expected_revision:StrictInt=Field(ge=1,le=2_000_000_000)

class SocRevision(Strict):
    expected_revision:StrictInt=Field(ge=1,le=2_000_000_000)
class SocRulesUpdate(Strict):
    expected_revision:StrictInt=Field(ge=0,le=2_000_000_000)
    config:Rules
class SocAssign(SocRevision):
    owner:str|None=Field(pattern=r"^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$")
class SocTransition(SocRevision):
    workflow:Literal["acknowledged","investigating","resolved"]
    confirm:StrictBool=False
class SocAction(SocRevision):
    action:Literal["capacity_review","service_health_review","certificate_review","configuration_review","connectivity_review","evidence_review","validate_retest"]
    outcome:Literal["planned","completed","blocked"]

class HistoryPolicy(Strict):
    expected_revision:StrictInt=Field(ge=0,le=2_000_000_000)
    hot_seconds:StrictInt=Field(ge=900,le=86400)
    hot_limit:StrictInt=Field(ge=128,le=2000)

def include_web(api,s,web_origins=None,history_storage=None):
    identity=Identity(s)
    mfa=Mfa(s)
    inventory=Assets(s)
    soc=Soc(s)
    siem=Siem(s)
    from .history import History
    history=History(s,*(history_storage or (None,None)))
    origins=ORIGINS if web_origins is None else frozenset(web_origins)
    def verify(r): csrf(r,origins)
    @api.get("/",include_in_schema=False)
    def index(): return FileResponse(ASSETS/"index.html",media_type="text/html")
    @api.get("/ui/assets/{name}",include_in_schema=False)
    def asset(name:str):
        allowed={"app.js":"text/javascript","style.css":"text/css"}
        if name not in allowed: deny(404,"not_found")
        return FileResponse(ASSETS/name,media_type=allowed[name])
    @api.post("/ui/api/login")
    def login(body:Login,r:Request):
        verify(r)
        # Evitar dejar una sesión activa olvidada al autenticar otra identidad.
        try: s.logout(token(r))
        except Rechazo as e:
            if e.status!=401: raise
        result=s.login(body.login,body.password,body.factor)
        t=result["access_token"]
        response=JSONResponse(s.me(t))
        response.set_cookie(COOKIE,t,max_age=result["expires_in"],secure=True,httponly=True,samesite="strict",path="/")
        return response
    @api.post("/ui/api/logout")
    def logout(r:Request):
        verify(r)
        try: s.logout(token(r))
        except Rechazo as e:
            if e.status!=401: raise
        response=Response(status_code=204)
        response.delete_cookie(COOKIE,secure=True,httponly=True,samesite="strict",path="/")
        return response
    @api.get("/ui/api/me")
    def me(r:Request): return s.me(token(r))
    @api.get("/ui/api/docs")
    def docs(r:Request,purpose:str):
        if purpose not in ("hr","operations"): deny(422,"invalid_request")
        return s.listing(token(r),purpose)
    @api.post("/ui/api/docs",status_code=201)
    def create(body:Create,r:Request):
        verify(r); return s.create(token(r),body.purpose,body.text)
    @api.get("/ui/api/docs/{doc}")
    def read(doc:str,r:Request): return s.read(token(r),obj_id(doc))
    @api.put("/ui/api/docs/{doc}")
    def update(doc:str,body:Update,r:Request):
        verify(r); return s.update(token(r),obj_id(doc),body.expected_version,body.text)
    @api.delete("/ui/api/docs/{doc}",status_code=204)
    def suppress(doc:str,r:Request):
        verify(r); s.suppress(token(r),obj_id(doc)); return Response(status_code=204)
    @api.post("/ui/api/docs/{doc}/intent")
    def intent(doc:str,body:Intent,r:Request):
        verify(r); return s.intent(token(r),obj_id(doc),body.version,body.digest,body.idempotency_key,body.confirm)
    @api.post("/ui/api/retrieve")
    def retrieve(body:Query,r:Request):
        verify(r); return s.retrieve(token(r),body.purpose,body.query)
    @api.get("/ui/api/overview")
    def overview(r:Request):
        with s.db.tx() as c:
            a=scoped(s,r,c)
            docs=c.all("""SELECT purpose,count(*) AS n FROM docs WHERE tenant=? AND deleted=0
                AND (?='manager' OR purpose='operations' OR owner=?) GROUP BY purpose""",audit_scope(a))
            intents=c.one("SELECT count(*) AS n FROM intents WHERE tenant=? AND (?='manager' OR actor=?)",audit_scope(a))["n"]
            events=c.one("SELECT count(*) AS n FROM audit WHERE tenant=? AND (?='manager' OR actor=?)",audit_scope(a))["n"]
            series=c.all("""SELECT event,count(*) AS n FROM audit WHERE tenant=? AND
                (?='manager' OR actor=?) GROUP BY event ORDER BY n DESC,event LIMIT 15""",audit_scope(a))
            recent=c.all("""SELECT seq,stamp,event,obj FROM audit WHERE tenant=? AND
                (?='manager' OR actor=?) ORDER BY seq DESC LIMIT 8""",audit_scope(a))
            return {"documents":{x["purpose"]:x["n"] for x in docs},"intents":intents,"events":events,
                    "series":[dict(x) for x in series],"recent":[dict(x) for x in recent],"ready":True}
    @api.get("/ui/api/users")
    def users(r:Request): return identity.users(token(r))
    @api.post("/ui/api/users",status_code=201)
    def create_user(body:CreateUser,r:Request):
        verify(r); return identity.create(token(r),body.alias,body.role)
    @api.put("/ui/api/users/{uid}")
    def update_user(uid:str,body:UpdateUser,r:Request):
        verify(r); return identity.update(token(r),obj_id(uid),body.expected_revision,body.role,body.enabled)
    @api.post("/ui/api/users/{uid}/revoke")
    def revoke_user(uid:str,r:Request):
        verify(r); return identity.revoke_target(token(r),obj_id(uid))
    @api.get("/ui/api/mfa")
    def mfa_status(r:Request): return mfa.status(token(r))
    @api.post("/ui/api/mfa/start")
    def mfa_start(body:MfaStart,r:Request):
        verify(r); return mfa.start(token(r),body.password,body.factor)
    def finish_mfa(result):
        response=JSONResponse(result)
        response.delete_cookie(COOKIE,secure=True,httponly=True,samesite="strict",path="/")
        return response
    @api.post("/ui/api/mfa/confirm")
    def mfa_confirm(body:MfaConfirm,r:Request):
        verify(r); return finish_mfa(mfa.confirm(token(r),body.enrollment,body.code))
    @api.post("/ui/api/mfa/rotate")
    def mfa_rotate(body:MfaRotate,r:Request):
        verify(r); return finish_mfa(mfa.rotate(token(r),body.password,body.factor))
    @api.get("/ui/api/assets")
    def list_assets(r:Request): return inventory.listing(token(r))
    @api.post("/ui/api/assets",status_code=201)
    def create_asset(body:AssetCreate,r:Request):
        verify(r); return inventory.create(token(r),body.label)
    @api.get("/ui/api/assets/{aid}")
    def asset_detail(aid:str,r:Request): return inventory.detail(token(r),obj_id(aid))
    @api.post("/ui/api/assets/{aid}/rotate")
    def rotate_agent(aid:str,body:AssetRevision,r:Request):
        verify(r); return inventory.change(token(r),obj_id(aid),body.expected_revision,True)
    @api.post("/ui/api/assets/{aid}/disable")
    def disable_agent(aid:str,body:AssetRevision,r:Request):
        verify(r); return inventory.change(token(r),obj_id(aid),body.expected_revision,False)
    @api.post("/agent/v1/heartbeat")
    def heartbeat(body:Telemetry,r:Request):
        headers=r.headers.getlist("authorization")
        if r.headers.getlist("cookie") or r.headers.getlist("origin") or len(headers)!=1 or not headers[0].startswith("Agent "):
            deny(401,"invalid_agent")
        return inventory.heartbeat(headers[0][6:],body)
    @api.post("/agent/v1/events")
    def ingest_events(body:Batch|BatchV2,r:Request):
        headers=r.headers.getlist("authorization")
        if r.headers.getlist("cookie") or r.headers.getlist("origin") or len(headers)!=1 or not headers[0].startswith("Agent "):
            deny(401,"invalid_agent")
        return siem.ingest(headers[0][6:],body)
    @api.get("/ui/api/siem")
    def siem_overview(r:Request): return siem.overview(token(r))
    @api.get("/ui/api/siem/events")
    def siem_search(r:Request,source:Source|None=None,code:Code|None=None,asset:str|None=None,mode:Mode|None=None,
                    hours:int=Param(default=24,ge=1,le=24),before:int=Param(default=9007199254740991,ge=1,le=9007199254740991),
                    limit:int=Param(default=50,ge=1,le=100)):
        return siem.search(token(r),source or "",code or "",obj_id(asset) if asset else "",hours,before,limit,mode or "")
    @api.get("/ui/api/siem/history/status")
    def history_status(r:Request):return history.status(token(r))
    @api.get("/ui/api/siem/history/resilience")
    def history_resilience(r:Request):return history.resilience(token(r))
    @api.post("/ui/api/siem/history/policy")
    def history_policy(body:HistoryPolicy,r:Request):
        verify(r);return history.configure(token(r),body.expected_revision,body.hot_seconds,body.hot_limit)
    @api.get("/ui/api/siem/history/events")
    def history_search(r:Request,source:Source|None=None,code:Code|None=None,asset:str|None=None,
                       before:int=Param(default=9007199254740991,ge=1,le=9007199254740991),
                       limit:int=Param(default=25,ge=1,le=50),
                       received_from:int=Param(default=0,ge=0,le=4102444800),
                       received_to:int=Param(default=4102444800,ge=0,le=4102444800)):
        return history.search(token(r),source or "",code or "",obj_id(asset) if asset else "",before,limit,received_from,received_to)
    @api.get("/ui/api/siem/events/{no}")
    def siem_detail(no:int,r:Request):
        if not 1<=no<=9007199254740991:deny(404,"not_found")
        return siem.detail(token(r),no)
    @api.post("/ui/api/siem/process")
    def siem_process(r:Request):
        verify(r);return siem.tick(token(r))
    @api.get("/ui/api/soc")
    def soc_overview(r:Request): return soc.overview(token(r))
    @api.put("/ui/api/soc/rules")
    def soc_rules(body:SocRulesUpdate,r:Request):
        verify(r);return soc.update_rules(token(r),body.expected_revision,body.config)
    @api.post("/ui/api/soc/sweep")
    def soc_sweep(r:Request):
        verify(r);return soc.sweep(token(r))
    @api.get("/ui/api/soc/{iid}")
    def soc_detail(iid:str,r:Request): return soc.detail(token(r),obj_id(iid))
    @api.post("/ui/api/soc/{iid}/assign")
    def soc_assign(iid:str,body:SocAssign,r:Request):
        verify(r);return soc.change(token(r),obj_id(iid),body.expected_revision,"assign",owner=body.owner)
    @api.post("/ui/api/soc/{iid}/transition")
    def soc_transition(iid:str,body:SocTransition,r:Request):
        verify(r);return soc.change(token(r),obj_id(iid),body.expected_revision,"transition",workflow=body.workflow,confirm=body.confirm)
    @api.post("/ui/api/soc/{iid}/action")
    def soc_action(iid:str,body:SocAction,r:Request):
        verify(r);return soc.change(token(r),obj_id(iid),body.expected_revision,"action",action=body.action,outcome=body.outcome)
    @api.get("/ui/api/settings")
    def settings(r:Request): return identity.settings(token(r))
    @api.post("/ui/api/sessions/revoke-others")
    def revoke_others(r:Request):
        verify(r); return identity.revoke_others(token(r))
    @api.get("/ui/api/intents")
    def intents(r:Request):
        with s.db.tx() as c:
            a=scoped(s,r,c)
            rows=c.all("""SELECT id,doc,version,digest,created FROM intents WHERE tenant=? AND
                (?='manager' OR actor=?) ORDER BY created DESC,id LIMIT 100""",audit_scope(a))
            return [dict(x) for x in rows]
    @api.get("/ui/api/audit")
    def audit(r:Request):
        with s.db.tx() as c:
            a=scoped(s,r,c)
            rows=c.all("""SELECT seq,stamp,actor,event,obj,hash FROM audit WHERE tenant=? AND
                (?='manager' OR actor=?) ORDER BY seq DESC LIMIT 100""",audit_scope(a))
            return [dict(x) for x in rows]
    @api.get("/ui/api/audit/check")
    def check(r:Request):
        with s.db.tx() as c:
            a=scoped(s,r,c,True)
            rows=c.all("SELECT seq,stamp,actor,event,obj,prev,hash FROM audit WHERE tenant=? ORDER BY seq LIMIT 5001",(a["tenant"],))
            if len(rows)>5000: return {"status":"limit","checked":0}
            prev="0"*64
            for n,row in enumerate(rows,1):
                digest=mac(bytes.fromhex(s.keys["audit"]),[a["tenant"],n,row["stamp"],row["actor"],row["event"],row["obj"],prev])
                if row["seq"]!=n or row["prev"]!=prev or not hmac.compare_digest(digest,row["hash"]):
                    return {"status":"invalid","checked":n-1}
                prev=digest
            return {"status":"valid","checked":len(rows),"head":prev}
    @api.post("/ui/api/drills/restore")
    def drill(r:Request):
        global last_drill
        verify(r)
        with s.db.tx() as c: scoped(s,r,c,True)
        if not DRILL_LOCK.acquire(blocking=False): deny(429,"drill_busy")
        try:
            now=time.monotonic()
            if now-last_drill<10: deny(429,"drill_busy")
            last_drill=now
            return restore_drill()
        finally: DRILL_LOCK.release()
