"""API FastAPI de laboratorio; API original Bearer y frontend de laboratorio separado, sin llamadas externas."""
import os
from contextlib import asynccontextmanager
import re
import threading
import time
from pathlib import Path
from typing import Literal
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, PlainTextResponse, Response
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt
from starlette.middleware.trustedhost import TrustedHostMiddleware
from .crypto import load_keyring
from .db import Database
from .service import Service, Rechazo, deny

MAX_BODY=270000   # cota de JSON incluyendo escape de texto UTF-8; además límite de plaintext 65536
PURPOSE=Literal["hr","operations"]

class Strict(BaseModel):
    model_config=ConfigDict(extra="forbid",strict=True)
class Login(Strict):
    login:str=Field(min_length=1,max_length=80)
    password:str=Field(min_length=1,max_length=128)
    factor:str|None=Field(default=None,pattern=r"^(?:[0-9]{6}|[a-f0-9]{32})$")
class Create(Strict):
    purpose:PURPOSE
    text:str=Field(min_length=1,max_length=65536)
class Update(Strict):
    expected_version:StrictInt=Field(ge=1,le=2_000_000_000)
    text:str=Field(min_length=1,max_length=65536)
class Intent(Strict):
    version:StrictInt=Field(ge=1,le=2_000_000_000)
    digest:str=Field(pattern=r"^[a-f0-9]{64}$")
    idempotency_key:str=Field(pattern=r"^[A-Za-z0-9_-]{8,80}$")
    confirm:StrictBool
class Query(Strict):
    purpose:PURPOSE
    query:str=Field(min_length=1,max_length=256)

def bearer(request):
    headers=request.headers.getlist("authorization")
    if len(headers)!=1: deny(401,"invalid_session")
    m=re.fullmatch(r"Bearer ([A-Za-z0-9_-]{43})",headers[0])
    if not m: deny(401,"invalid_session")
    return m.group(1)

def obj_id(doc):
    if not re.fullmatch(r"[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}",doc): deny(404,"not_found")
    return doc

class Meter:
    def __init__(self):
        self.lock=threading.Lock(); self.counts={}; self.seconds=0.0
    def observe(self,status,elapsed):
        k=str(status//100)+"xx"
        if k not in ("2xx","3xx","4xx","5xx"): k="other"
        with self.lock:
            self.counts[k]=self.counts.get(k,0)+1; self.seconds+=elapsed
    def render(self):
        with self.lock:
            out=["# TYPE lab32_http_requests_total counter"]
            out.extend(f'lab32_http_requests_total{{status_class="{k}"}} {v}' for k,v in sorted(self.counts.items()))
            out.extend(["# TYPE lab32_http_duration_seconds_sum counter",f"lab32_http_duration_seconds_sum {self.seconds:.6f}"])
            return "\n".join(out)+"\n"

class Boundary:
    """ASGI: límite antes de JSON, encabezados y métrica de cardinalidad cerrada."""
    def __init__(self,app,meter):
        self.app,self.meter=app,meter
    async def __call__(self,scope,receive,send):
        if scope["type"]!="http": return await self.app(scope,receive,send)
        began=time.monotonic(); status=500
        async def guarded(message):
            nonlocal status
            if message["type"]=="http.response.start":
                status=message["status"]
                path=scope.get("path","")
                csp=(b"default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; img-src 'self'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'; object-src 'none'" if path=="/" else b"default-src 'none'; frame-ancestors 'none'")
                message["headers"] += [(b"cache-control",b"no-store"),(b"x-content-type-options",b"nosniff"),
                                      (b"referrer-policy",b"no-referrer"),(b"content-security-policy",csp)]
            await send(message)
        async def error(code,tag):
            await JSONResponse({"error":tag},status_code=code)(scope,receive,guarded)
        try:
            hdr=scope["headers"]
            if sum(len(k)+len(v) for k,v in hdr)>16384 or len(hdr)>80:
                return await error(431,"header_limit")
            body_limit=4096 if scope.get("path") in ("/agent/v1/heartbeat","/agent/v1/events") or scope.get("path","").startswith(("/ui/api/soc","/ui/api/siem")) else MAX_BODY
            lengths=[v for k,v in hdr if k==b"content-length"]
            enc=[v for k,v in hdr if k==b"content-encoding"]
            if enc and enc!=[b"identity"]: return await error(415,"encoding_unsupported")
            if len(lengths)>1 or (lengths and not re.fullmatch(rb"[0-9]{1,9}",lengths[0])): return await error(400,"invalid_length")
            if lengths and int(lengths[0])>body_limit: return await error(413,"body_limit")
            if scope["method"] in ("POST","PUT","PATCH"):
                ct=[v.split(b";",1)[0].strip().lower() for k,v in hdr if k==b"content-type"]
                if ct!=[b"application/json"]: return await error(415,"json_required")
            data=bytearray()
            while True:
                msg=await receive()
                if msg["type"]=="http.disconnect": return
                if msg["type"]!="http.request": return await error(400,"bad_request")
                chunk=msg.get("body",b"")
                if len(data)+len(chunk)>body_limit: return await error(413,"body_limit")
                data.extend(chunk)
                if not msg.get("more_body",False): break
            if lengths and int(lengths[0])!=len(data): return await error(400,"invalid_length")
            delivered=False
            async def replay():
                nonlocal delivered
                if not delivered:
                    delivered=True
                    return {"type":"http.request","body":bytes(data),"more_body":False}
                return await receive()
            await self.app(scope,replay,guarded)
        finally:
            self.meter.observe(status,time.monotonic()-began)

def create_app(s:Service,web_origins=None,lifespan=None,history_storage=None):
    api=FastAPI(title="LAB32",docs_url=None,redoc_url=None,openapi_url=None,debug=False,lifespan=lifespan)
    from .db_pool import DatabaseUnavailable
    @api.exception_handler(DatabaseUnavailable)
    async def unavailable(_request,_exc):
        return JSONResponse({"error":"database_unavailable"},status_code=503,headers={"Retry-After":"2"})
    meter=Meter()
    api.add_middleware(TrustedHostMiddleware,allowed_hosts=["lab.test","localhost","127.0.0.1","api"])
    api.add_middleware(Boundary,meter=meter)
    @api.exception_handler(Rechazo)
    async def rejection(_request,exc):
        return JSONResponse({"error":exc.code},status_code=exc.status,headers={"WWW-Authenticate":"Bearer"} if exc.status==401 else {})
    @api.exception_handler(RequestValidationError)
    async def invalid(_request,_exc):
        return JSONResponse({"error":"invalid_request"},status_code=422)
    @api.exception_handler(Exception)
    async def fail(_request,_exc):
        # Deliberately no detail/trace/body in client. Production needs protected incident telemetry.
        return JSONResponse({"error":"internal_error"},status_code=500,headers={"Cache-Control":"no-store","X-Content-Type-Options":"nosniff"})
    @api.get("/live")
    def live(): return {"status":"live"}
    @api.get("/ready")
    def ready():
        with s.db.tx() as c: s.ready(c); c.one("SELECT 1 AS n")
        return {"status":"ready"}
    @api.get("/metrics")
    def metrics():
        rendered=meter.render()
        if hasattr(s.db,"stats"):
            stats=s.db.stats()
            for key in ("pool_size","pool_available","requests_waiting"):
                rendered+=f"# TYPE lab32_db_{key} gauge\nlab32_db_{key} {stats[key]}\n"
            for key in ("requests_num","requests_queued","requests_errors","connections_num","connections_errors"):
                rendered+=f"# TYPE lab32_db_{key}_total counter\nlab32_db_{key}_total {stats[key]}\n"
        return PlainTextResponse(rendered,media_type="text/plain; version=0.0.4")
    @api.post("/login")
    def login(body:Login): return s.login(body.login,body.password,body.factor)
    @api.post("/logout",status_code=204)
    def logout(r:Request): s.logout(bearer(r)); return Response(status_code=204)
    @api.get("/me")
    def me(r:Request): return s.me(bearer(r))
    @api.post("/docs",status_code=201)
    def create(body:Create,r:Request): return s.create(bearer(r),body.purpose,body.text)
    @api.get("/docs")
    def listing(purpose:PURPOSE,r:Request): return s.listing(bearer(r),purpose)
    @api.get("/docs/{doc}")
    def read(doc:str,r:Request): return s.read(bearer(r),obj_id(doc))
    @api.put("/docs/{doc}")
    def update(doc:str,body:Update,r:Request): return s.update(bearer(r),obj_id(doc),body.expected_version,body.text)
    @api.delete("/docs/{doc}",status_code=204)
    def suppress(doc:str,r:Request): s.suppress(bearer(r),obj_id(doc)); return Response(status_code=204)
    @api.post("/docs/{doc}/intent")
    def intent(doc:str,body:Intent,r:Request): return s.intent(bearer(r),obj_id(doc),body.version,body.digest,body.idempotency_key,body.confirm)
    @api.post("/retrieve")
    def retrieve(body:Query,r:Request): return s.retrieve(bearer(r),body.purpose,body.query)
    from .web import include_web
    include_web(api,s,web_origins,history_storage)
    return api

def factory():
    root=Path(os.environ.get("LAB32_DIR","./.lab32"))
    keys=load_keyring(root/"keys.json")
    from .history_store import load_storage
    history_storage=load_storage(root,optional=True)
    dsn_path=os.environ.get("LAB32_DSN_FILE")
    pool_size=os.environ.get("LAB32_POOL_SIZE")
    if pool_size is not None:
        if not dsn_path or os.environ.get("LAB32_PRIVATE_COMPOSE")!="1" or pool_size not in tuple(str(i) for i in range(1,9)):
            raise ValueError("pool requires explicit private Compose profile and size 1..8")
        from .pg_siem_worker import read_dsn
        from .db_pool import PooledDatabase
        db=PooledDatabase(read_dsn(Path(dsn_path),"lab32_runtime",compose=True),int(pool_size))
    else:
        db=Database(dsn=Path(dsn_path).read_text().strip()) if dsn_path else Database(sqlite_path=root/"lab.db")
    from .config import Policy
    from .migrations import assert_schema
    policy=Policy.load(os.environ.get("LAB32_CONFIG_FILE"))
    # Read-only startup gate. Migrations require an explicit operating step.
    if pool_size is not None:
        @asynccontextmanager
        async def lifespan(_app):
            with db:
                with db.tx() as c: assert_schema(c)
                yield
        return create_app(Service(db,keys,policy=policy),lifespan=lifespan,history_storage=history_storage)
    with db.tx() as c: assert_schema(c)
    return create_app(Service(db,keys,policy=policy),history_storage=history_storage)
