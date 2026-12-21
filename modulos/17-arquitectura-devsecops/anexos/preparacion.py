"""Contexto reproducible de aula; no abre sockets al cargar."""
from pathlib import Path
import sys,json
from dataclasses import replace
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import dfd as d, datos as da, stride as st, riesgo as ri, trazabilidad as tr, origen as o, proxy as p
import proyeccion as pr, contexto as ct, segmentos as sg, config as cfg, sast as sa, sca as sc, sbom as sb
import artefacto as ar, procedencia as po, cicd as ci, gate as g, despliegue as de, integrador as it
def rechazo(fn,*args,**kw):
    try:fn(*args,**kw)
    except ValueError:return "ValueError"
    return "NO_RECHAZADO"
ns={n.id:n for n in d.NODOS};fs={f.id:f for f in d.FLUJOS}
amen={x.id:x for x in st.AMENAZAS}
t=ct.crear("AUTOR-A","A","D-1","resumir")
ids_baja={**ct.IDENTIDADES,"AUTOR-A":replace(ct.IDENTIDADES["AUTOR-A"],activo=False)}
inv=sb.construir(sc.LOCK,sb.GRAFO)
f=ar.fuentes();z=ar.construir_zip(f);declaracion=po.declarar(f,z)
r="a"*64;a="b"*64
e=[g.Evidencia(k,r,a,"PASA") for k in sorted(g.CHECKS)]
def gate(es=None,rev=None,art=None,ap=False):
    return g.evaluar(e if es is None else es,r,a,r if rev is None else rev,a if art is None else art,ap)
def plan(job,**kw):return {**ci.PLAN,job:{**ci.PLAN[job],**kw}}
