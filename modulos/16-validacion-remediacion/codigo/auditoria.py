"""Eventos de una operación con campos cerrados y sin datos de documento."""
import json
from entrada import identificador
OPERACIONES={"leer","enviar","aprobar","archivar"}
RESULTADOS={"permitido","denegado","conflicto","entrada","error"}
CAMPOS={"correlacion","actor","tenant","accion","resultado","version"}
def evento(correlacion,actor,tenant,accion,resultado,version):
    for x in (correlacion,actor,tenant):identificador(x)
    if accion not in OPERACIONES or resultado not in RESULTADOS:raise ValueError("categoría")
    if type(version) is not int or version<0:raise ValueError("versión")
    return dict(zip(("correlacion","actor","tenant","accion","resultado","version"),
                    (correlacion,actor,tenant,accion,resultado,version)))
def serializar(x):
    if set(x)!=CAMPOS:raise ValueError("campos")
    e=evento(*(x[k] for k in ("correlacion","actor","tenant","accion","resultado","version")))
    return json.dumps(e,sort_keys=True,separators=(",",":"),ensure_ascii=True)
def ejemplo():return serializar(evento("C-1","ANA","A","leer","denegado",0))
if __name__=="__main__":print(ejemplo())
