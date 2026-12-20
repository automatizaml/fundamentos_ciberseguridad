"""Valores sintéticos de los catálogos A–C. Cargar con PYTHONPATH=codigo python3 -Bi anexos/preparacion.py."""
import alcance as al, cambios as ca, amenazas as am, matriz as ma, muestreo as mu
import oraculos as ora, presupuesto as pre, evidencia as ev, configuracion as conf
import triage as tr, prioridad as pr, flujo as fl, metricas as me, reporte as re, integrador as inte
import json, csv, io, hashlib, math
from dataclasses import replace
from datetime import timedelta, date
from fractions import Fraction as F
E=ma.Estado
a=al.ejemplo()
s=al.Solicitud("evaluador-a","portal-lab",al.Accion.PROBAR,al.T0)
p=ca.proponer(a,a.permisos,a.excluidos)
casos=[ma.Caso("T1","C1","A1",3),ma.Caso("T2","C2","A1",1),ma.Caso("T3","C3","A2",2)]
rs=[ma.Resultado("T1",E.PASA,"B1","E1"),ma.Resultado("T2",E.FALLA,"B1","E2")]
o=ora.Observacion(True,True,403,2,2,True)
def sim_pres(tiempos,latencias):
    g=pre.Guardia(pre.Limites(2,1,100,0,10))
    out=[]
    for t,l in zip(tiempos,latencias):
        v=g.reservar(t,alcance_ok=True,salud_ok=True,latencia_ms=l)
        out.append(v)
        if v[0]: g.liberar()
    return out
b=ev.sintetizar({"caso":"T1","build":"B1","estado":"pasa","codigo":403})
m=ev.manifiesto({"E1":b})
reglas=[conf.Regla("T1","debug",False),conf.Regla("T2","registro",True)]
alerta=tr.Alerta("HERRA","A1","COMP","C1","B1","E1")
hoy=date(2026,12,20)
ctx=pr.Contexto(True,False,"interna",1,True)
h=fl.declarar(fl.confirmar(fl.Hallazgo("H1","B1"),"E1"),"B2","dev-a")
def rt(**kw):
    args=dict(build="B2",evaluador="eval-b",evidencia="E2",mismo_control=True,base_pasa=True,denegacion_pasa=True)
    return fl.retest(h,**dict(args,**kw))
t=me.Ticket("H1",al.T0,al.T0+timedelta(hours=1),al.T0+timedelta(hours=3))
f=re.Fila("H1","T1","B1",E.FALLA,"E1","P1")
