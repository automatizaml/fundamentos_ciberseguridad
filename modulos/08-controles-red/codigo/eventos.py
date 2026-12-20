"""Valida y agrega eventos sintéticos minimizados. No ingiere logs reales."""
import json
from collections import Counter

CAMPOS={"id","ts","punto","decision","motivo"}
PUNTOS={"edge","host","proxy","pdp","app"}
DECISIONES={"allow","deny"}
MOTIVOS={"regla","default","estado","tenant","mfa","riesgo","limite","ruta"}
FIXTURE=[
    '{"id":"s1","ts":1,"punto":"edge","decision":"allow","motivo":"regla"}',
    '{"id":"s1","ts":2,"punto":"proxy","decision":"allow","motivo":"ruta"}',
    '{"id":"s1","ts":3,"punto":"pdp","decision":"deny","motivo":"tenant"}',
    '{"id":"s2","ts":4,"punto":"host","decision":"deny","motivo":"default"}',
    '{"id":"s3","ts":5,"punto":"proxy","decision":"deny","motivo":"limite"}',
]

def validar(linea):
    if not isinstance(linea,str) or len(linea)>512:
        raise ValueError("tamaño")
    def sin_duplicados(pares):
        d={}
        for k,v in pares:
            if k in d: raise ValueError("campo duplicado")
            d[k]=v
        return d
    x=json.loads(linea,object_pairs_hook=sin_duplicados)
    if not isinstance(x,dict) or set(x)!=CAMPOS:
        raise ValueError("esquema")
    if (not isinstance(x["id"],str) or not 1<=len(x["id"])<=24 or not x["id"].isascii()
        or not x["id"].isalnum() or type(x["ts"]) is not int or x["ts"]<0):
        raise ValueError("metadatos")
    for k,permitidos in (("punto",PUNTOS),("decision",DECISIONES),("motivo",MOTIVOS)):
        if not isinstance(x[k],str) or x[k] not in permitidos:
            raise ValueError("dominio")
    return x


def resumir(lineas):
    c=Counter(); rutas={}
    for i,linea in enumerate(lineas):
        if i>=1000: raise ValueError("tope")
        x=validar(linea)
        c[(x["punto"],x["decision"],x["motivo"])]+=1
        rutas.setdefault(x["id"],[]).append((x["ts"],x["punto"],x["decision"]))
    return dict(c),{k:sorted(v) for k,v in rutas.items()}


if __name__=="__main__":
    conteo,flujos=resumir(FIXTURE)
    for k,v in sorted(conteo.items()): print(*k,v)
    print("s1",flujos["s1"])
