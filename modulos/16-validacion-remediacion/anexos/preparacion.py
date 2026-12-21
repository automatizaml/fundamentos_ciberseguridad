"""Contexto de aula para reproducir los catálogos A-C. No abre conexiones externas."""
from pathlib import Path
import sys
from datetime import datetime,timedelta
from dataclasses import replace
import json,sqlite3
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import alcance as al, contratos as co, cobertura as cv, entrada as en, permisos as pe, flujo as fl
import repositorio as db, app, idempotencia as idem, cache_control as cc, cuotas as cu, auditoria as au
import restauracion as rs, evidencia as ev, retest as rt, cambio as ca, integrador as it, expediente as ex
def rechazo(fn,*args,**kw):
    try:fn(*args,**kw)
    except (ValueError,sqlite3.IntegrityError) as e:return type(e).__name__
    return "NO_RECHAZADO"
t=datetime(2026,12,20,12,tzinfo=al.UTC)
a=al.Alcance(al.LAB,t,t+timedelta(hours=1),frozenset({"leer","retest"}),True,"lab-v2")
c=co.Contrato("C-1",404,0,1,frozenset({"error"}))
r=co.Resultado(404,0,1,frozenset({"error"}))
plan=["a","b","c","d","e"];obs={"a":"PASA","b":"PASA","c":"FALLA","d":"BLOQUEADO"}
s=pe.sujetos();doc=pe.Recurso("D-1","A","ANA","revision")
def buscar(tenant,id):
    c=db.preparar()
    try:
        row=db.buscar(c,tenant,id)
        return None if row is None else (row[0].id,row[0].tenant,row[1],row[0].estado,row[2])
    finally:c.close()
def escenario(acciones):
    p=app.Portal()
    try:
        respuestas=[p.operar(*x) for x in acciones]
        return {"respuestas":respuestas,"estado":[(x[0],x[1],x[4],x[5]) for x in p.estado()],
                "eventos":[json.loads(x[0])["resultado"] for x in p.eventos()],
                "transaccion":p.c.in_transaction}
    finally:p.cerrar()
def cascada():
    c=db.preparar()
    try:
        r,_,v=db.buscar(c,"A","D-1")
        return [db.actualizar(c,r,v,"revision"),db.actualizar(c,r,v,"revision")]
    finally:c.close()
def identidad_fk():
    c=db.preparar()
    try:return rechazo(c.execute,"INSERT INTO documento VALUES(?,?,?,?,?,?)",("A","D-3","DANI","X","borrador",1))
    finally:c.close()
def libro():
    l=idem.Libro();l.guardar("A","ANA","K",sol,(200,2),True);return l
sol={"id":"D-1","accion":"enviar","version":1}
def cache():
    c=cc.Cache();c.poner(s["ANA"],aprobado,2,"p1","Informe A");return c
aprobado=replace(doc,estado="aprobado")
def cuota(acciones):
    p=cu.Presupuesto(3,10)
    return [p.consumir(*x) for x in acciones]
e=au.evento("C-1","ANA","A","leer","denegado",0)
f={"caso":"C-1","revision":"v2","contrato":"R","observacion":"404","resultado":"PASA"}
m=ev.manifiesto([f])
ant=dict(caso="C-1",contrato="R",fixture="F",alcance="lab",revision="v1",resultado="FALLA",procedencia="simulado")
des={**ant,"revision":"v2","resultado":"PASA","procedencia":"observado"}
controles={k:"PASA" for k in ca.REQUERIDOS}
