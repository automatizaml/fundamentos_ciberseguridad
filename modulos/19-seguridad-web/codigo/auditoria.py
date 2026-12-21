"""Salida de auditoría minimizada, sin contenido, URL, token o nombres de archivo."""
import json
from acceso import ACTORES
def evento(sujeto,accion,resultado,correlacion):
    if not isinstance(sujeto,str) or sujeto not in ACTORES or accion not in ("leer","editar","cargar","descargar","egreso") or resultado not in ("PASA","DENEGADO","ERROR"):
        raise ValueError("evento")
    if type(correlacion) is not int or not 1<=correlacion<=999999:raise ValueError("correlación")
    return json.dumps({"actor":sujeto,"tenant":ACTORES[sujeto].tenant,"accion":accion,"resultado":resultado,"correlacion":correlacion},sort_keys=True)
def ejemplo():return evento("ana","editar","DENEGADO",10)
if __name__=="__main__":print(ejemplo())
