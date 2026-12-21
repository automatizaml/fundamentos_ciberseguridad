"""API FastAPI sólo ASGI en memoria: no puerto, DSN ni autenticación real."""
import asyncio,json
from fastapi import FastAPI,Request,HTTPException
from fastapi.responses import JSONResponse,Response
from starlette.middleware.cors import CORSMiddleware
from httpx import ASGITransport,AsyncClient
from acceso import obtener,dto
from propiedades import editar
from csrf import Tokens
from peticion import autorizar,ORIGEN
from cabeceras import BASE
from descarga import entregar
MAX_BODY=512
def pares(pairs):
    d={}
    for k,v in pairs:
        if k in d:raise ValueError("duplicada")
        d[k]=v
    return d
def crear_app():
    app=FastAPI(docs_url=None,redoc_url=None,openapi_url=None)
    tokens=Tokens();emitidos={s:tokens.emitir("sesion-"+t) for s,t in (("ana","A"),("bea","B"))}
    # Roles sintéticos por header: esto NO debe ser utilizado como autenticación.
    cambios={}
    @app.middleware("http")
    async def seguridad(request,call_next):
        r=await call_next(request)
        for k,v in BASE.items():
            if k not in r.headers:r.headers[k]=v
        return r
    app.add_middleware(CORSMiddleware,allow_origins=[ORIGEN],allow_credentials=True,
      allow_methods=["GET","POST"],allow_headers=["Content-Type","X-CSRF-Token","X-Aula-Actor"])
    def actor(request):return request.headers.get("X-Aula-Actor","")
    @app.get("/documentos/{tenant}/{id}")
    async def ver(tenant:str,id:int,request:Request):
        d=obtener(actor(request),tenant,id,"leer")
        if d is None:raise HTTPException(404,"no disponible")
        r=dto(d);r["titulo"]=cambios.get((tenant,id),r["titulo"])
        return r
    @app.get("/descarga/{tenant}/{id}")
    async def descargar(tenant:str,id:int,request:Request):
        status,h,b=entregar(actor(request),tenant,id)
        return Response(content=b,status_code=status,headers=h)
    @app.post("/documentos/{tenant}/{id}/titulo")
    async def cambiar(tenant:str,id:int,request:Request):
        s=actor(request)
        token_ok=tokens.verificar({"ana":"sesion-A","bea":"sesion-B"}.get(s),request.headers.get("X-CSRF-Token"))
        if not autorizar(request.method,request.headers.get("Origin"),request.headers.get("Sec-Fetch-Site"),
                         request.headers.get("Content-Type"),token_ok):
            raise HTTPException(403,"no autorizado")
        if obtener(s,tenant,id,"editar") is None:raise HTTPException(404,"no disponible")
        raw=bytearray()
        async for parte in request.stream():
            if len(raw)+len(parte)>MAX_BODY:raise HTTPException(413,"tamaño")
            raw.extend(parte)
        try:
            p=json.loads(bytes(raw).decode("utf-8"),object_pairs_hook=pares)
            r=editar(s,tenant,id,p)
        except (ValueError,RecursionError):raise HTTPException(422,"contrato")
        cambios[(tenant,id)]=r["titulo"]
        return JSONResponse(r)
    return app,emitidos

async def ejecutar():
    app,t=crear_app()
    h={"X-Aula-Actor":"ana"}
    ok={**h,"Origin":ORIGEN,"Sec-Fetch-Site":"same-origin","X-CSRF-Token":t["ana"],"Content-Type":"application/json"}
    async with AsyncClient(transport=ASGITransport(app=app),base_url="https://portal.lab.test",trust_env=False) as c:
        antes=await c.get("/documentos/A/1",headers=h)
        otro=await c.get("/documentos/B/1",headers=h)
        sin_token=await c.post("/documentos/A/1/titulo",json={"titulo":"Cambio"},headers={**ok,"X-CSRF-Token":""})
        errado=await c.post("/documentos/A/1/titulo",json={"titulo":"Cambio"},headers={**ok,"Origin":"https://otro.lab.test"})
        extra=await c.post("/documentos/A/1/titulo",json={"titulo":"Cambio","estado":"firmado"},headers=ok)
        duplicado=await c.post("/documentos/A/1/titulo",content=b'{"titulo":"Uno","titulo":"Dos"}',headers=ok)
        grande=await c.post("/documentos/A/1/titulo",content=b" "*513,headers=ok)
        intacto=await c.get("/documentos/A/1",headers=h)
        valido=await c.post("/documentos/A/1/titulo",json={"titulo":"Informe <Q1> & cierre"},headers=ok)
        despues=await c.get("/documentos/A/1",headers=h)
        b=await c.get("/documentos/B/1",headers={"X-Aula-Actor":"bea"})
        archivo=await c.get("/descarga/A/1",headers=h)
        pre=await c.options("https://api.lab.test/documentos/A/1/titulo",headers={"Origin":ORIGEN,"Access-Control-Request-Method":"POST","Access-Control-Request-Headers":"content-type,x-csrf-token,x-aula-actor"})
        pre_mal=await c.options("https://api.lab.test/documentos/A/1/titulo",headers={"Origin":"https://otro.lab.test","Access-Control-Request-Method":"POST"})
        return {"estados":[r.status_code for r in (antes,otro,sin_token,errado,extra,duplicado,grande,intacto,valido,despues,b,archivo,pre,pre_mal)],
         "antes":antes.json(),"intacto":intacto.json()==antes.json(),"despues":despues.json(),"B":b.json(),
         "dto":sorted(despues.json()),"headers":all(despues.headers.get(k)==v for k,v in BASE.items()),
         "descarga_attachment":archivo.headers.get("Content-Disposition","").startswith("attachment;"),
         "cors":pre.headers.get("Access-Control-Allow-Origin")==ORIGEN and "Origin" in pre.headers.get("Vary",""),
         "cors_ajeno":pre_mal.headers.get("Access-Control-Allow-Origin") is None}
def ejemplo():return asyncio.run(ejecutar())
if __name__=="__main__":print(ejemplo())
