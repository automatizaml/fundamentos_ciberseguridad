"""Herramientas de RAG con operaciones fijas y autorización de objeto; no LLM."""
from acceso import obtener,dto
def herramienta(sujeto,tenant,solicitud):
    if type(solicitud) is not dict or set(solicitud)!={"accion","id"} or solicitud["accion"]!="resumen" or type(solicitud["id"]) is not int:return None
    return dto(obtener(sujeto,tenant,solicitud["id"],"leer"))
def ejemplo():return {"propio":herramienta("ana","A",{"accion":"resumen","id":1}),
 "ajeno":herramienta("ana","B",{"accion":"resumen","id":1}),"otra_accion":herramienta("ana","A",{"accion":"otra","id":1})}
if __name__=="__main__":print(ejemplo())
