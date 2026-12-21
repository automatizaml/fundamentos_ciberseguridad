"""Valida propuestas no confiables; sin LLM, red ni ejecución externa."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Autoridad:
    sujeto:str
    tenant:str
    scopes:frozenset
    docs:frozenset
def propuesta(ctx,p):
    if not isinstance(p,dict) or set(p)!={"herramienta","doc"} or type(p["doc"]) is not int:return "ESQUEMA"
    if p["herramienta"]!="consultar_documento":return "HERRAMIENTA"
    if "rag:read" not in ctx.scopes or p["doc"] not in ctx.docs:return "DENEGADO"
    return "PERMITIDO_LECTURA"
def demo():
    c=Autoridad("u1","A",frozenset({"rag:read"}),frozenset({1}))
    return {"lee":propuesta(c,{"herramienta":"consultar_documento","doc":1}),
            "otro":propuesta(c,{"herramienta":"consultar_documento","doc":2}),
            "extra":propuesta(c,{"herramienta":"consultar_documento","doc":1,"tenant":"B"}),
            "mutacion":propuesta(c,{"herramienta":"firmar","doc":1})}
if __name__=="__main__":print(demo())
