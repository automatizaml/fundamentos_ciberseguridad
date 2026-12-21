"""API ASGI real sólo in-process. No login/IdP ni servidor público."""
import asyncio, json
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
import httpx
from jwt_seguro import Emisor,validar
from identidad import A,B
from politica import DOCS,decidir
from rag_acl import recuperar
from auditoria import evento
def construir(emisor):
    app=FastAPI(docs_url=None,redoc_url=None,openapi_url=None)
    app.state.titulos={1:"Contrato A",2:"Contrato B",3:"Cierre A"}
    app.state.eventos=[]
    app.state.principales={"u1":A,"u2":B}
    def auth(req):
        values=req.headers.getlist("authorization")
        if len(values)!=1 or not values[0].startswith("Bearer "):
            raise HTTPException(401,"credencial requerida",headers={"WWW-Authenticate":"Bearer"})
        c=validar(values[0][7:],emisor.claves)
        if not c:raise HTTPException(401,"credencial inválida",headers={"WWW-Authenticate":"Bearer"})
        s=app.state.principales.get(c["sub"])
        if s is None or not s.activo or s.tenant!=c["tenant"] or s.version!=c["ver"]:
            raise HTTPException(401,"identidad no vigente",headers={"WWW-Authenticate":"Bearer"})
        return s,frozenset(c["scope"].split())
    def log(s,accion,ok):
        app.state.eventos.append(evento(accion,"PERMITIDO" if ok else "DENEGADO",s.sid,s.tenant,len(app.state.eventos)+1,s.version))
    def permiso(req,id,accion):
        s,p=auth(req);d=DOCS.get(id)
        ok=bool(d and decidir(s,p,accion,d));log(s,"leer" if accion=="doc:read" else "editar",ok)
        if not ok:raise HTTPException(404,"recurso no disponible")
        return s
    async def body(req):
        if req.headers.get("content-type","").split(";")[0].lower()!="application/json":raise HTTPException(415)
        b=bytearray()
        async for fragmento in req.stream():
            b.extend(fragmento)
            if len(b)>512:raise HTTPException(413)
        def pares(items):
            d={}
            for k,v in items:
                if k in d:raise ValueError("duplicado")
                d[k]=v
            return d
        try:return json.loads(b,object_pairs_hook=pares,parse_constant=lambda x:(_ for _ in ()).throw(ValueError("constante")))
        except (ValueError,UnicodeError):raise HTTPException(422)
    @app.middleware("http")
    async def no_cache(req,call_next):
        r=await call_next(req);r.headers["Cache-Control"]="no-store";return r
    @app.get("/documentos/{id}")
    async def leer(req:Request,id:int):
        permiso(req,id,"doc:read")
        return {"id":id,"titulo":app.state.titulos[id],"estado":DOCS[id].estado}
    @app.patch("/documentos/{id}")
    async def editar(req:Request,id:int):
        permiso(req,id,"doc:edit")
        d=await body(req)
        if not isinstance(d,dict) or set(d)!={"titulo"} or not isinstance(d["titulo"],str) or not 1<=len(d["titulo"])<=80:
            raise HTTPException(422)
        # Fixture sin await entre autorización repetida y mutación.
        permiso(req,id,"doc:edit")
        app.state.titulos[id]=d["titulo"]
        return {"id":id,"titulo":d["titulo"]}
    @app.get("/rag")
    async def rag(req:Request,q:str):
        s,p=auth(req);ok="rag:read" in p
        log(s,"rag",ok)
        if not ok:raise HTTPException(403)
        if len(q)>256:raise HTTPException(422)
        return {"fragmentos":recuperar(s.sid,s.tenant,q,s.version)}
    return app

async def demostrar():
    e=Emisor();app=construir(e)
    a=e.emitir(scopes="doc:read doc:edit rag:read"); b=e.emitir(sujeto="u2",tenant="B",scopes="doc:read rag:read")
    lector=e.emitir(scopes="doc:read"); otro=e.emitir(aud="otro")
    h=lambda t:{"Authorization":"Bearer "+t}
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),base_url="https://api.lab.test") as c:
        r=[]
        async def caso(m,path,t=None,**kw):
            x=await c.request(m,path,headers=h(t) if t else {},**kw);r.append(x.status_code);return x
        await caso("GET","/documentos/1")
        await caso("GET","/documentos/1",otro)
        await caso("GET","/documentos/1",a)
        await caso("GET","/documentos/2",a)
        await caso("PATCH","/documentos/2",a,json={"titulo":"Cambio"})
        await caso("PATCH","/documentos/1",lector,json={"titulo":"Cambio"})
        await caso("PATCH","/documentos/3",a,json={"titulo":"Cambio"})
        await caso("PATCH","/documentos/1",a,json={"titulo":"Cambio","tenant":"B"})
        await caso("PATCH","/documentos/1",a,json={"titulo":"x"*1000})
        intacto=app.state.titulos=={1:"Contrato A",2:"Contrato B",3:"Cierre A"}
        await caso("PATCH","/documentos/1",a,json={"titulo":"Informe A"})
        x=await caso("GET","/documentos/1",a)
        y=await caso("GET","/documentos/2",b)
        await caso("GET","/rag?q=contrato",lector)
        ar=await caso("GET","/rag?q=contrato",a)
        br=await caso("GET","/rag?q=contrato",b)
        from identidad import baja
        app.state.principales["u1"]=baja(A)
        await caso("GET","/documentos/1",a)
        return {"estados":r,"intacto":intacto,"A":x.json()["titulo"],"B":y.json()["titulo"],
                "rag_A":[z["id"] for z in ar.json()["fragmentos"]],"rag_B":[z["id"] for z in br.json()["fragmentos"]],
                "cache":x.headers.get("Cache-Control"),"eventos":len(app.state.eventos)}
def demo():return asyncio.run(demostrar())
if __name__=="__main__":print(demo())
