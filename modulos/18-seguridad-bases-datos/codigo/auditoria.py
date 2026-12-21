"""Evento JSON con lista de campos permitidos. No recibe ni registra SQL o valores privados."""
from identidad import ACTORES
import json
def evento(actor,op,resultado,correlacion):
    if actor not in ACTORES or op not in ("leer","firmar","restaurar") or resultado not in ("PASA","DENEGADO","ERROR"):
        raise ValueError("evento")
    if type(correlacion) is not int or not 1<=correlacion<=999999:raise ValueError("correlación")
    return json.dumps({"actor":actor,"tenant":ACTORES[actor].tenant,"operacion":op,"resultado":resultado,"correlacion":correlacion},sort_keys=True)
def ejemplo():return evento("ana","leer","PASA",1)
if __name__=="__main__":print(ejemplo())
