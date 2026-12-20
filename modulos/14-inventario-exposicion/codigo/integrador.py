"""Informe offline a partir del fixture fijo: diferencias, no escaneo."""
import json
from pathlib import Path
from deriva import Entrada,Snapshot,comparar,indexar
from capas import evaluar,ejemplo,Estado,Capa
from dataclasses import replace


def ejecutar():
    f=json.loads((Path(__file__).resolve().parents[1]/"fixtures"/"portal.json").read_text())
    if f["evaluacion"]!="LAB14-001":raise ValueError("fixture inesperado")
    snaps=[Snapshot(s["revision"],tuple(Entrada(*e) for e in s["servicios"]),frozenset(s["cobertura"])) for s in f["snapshots"]]
    s1,s2=snaps
    x=comparar(s1,s2)
    esperados={(a,n,s):p for a,n,s,p in f["esperados"]}
    observados=indexar(s2)
    discrepancias=tuple(sorted(k for k in esperados.keys()&observados.keys() if esperados[k]!=observados[k]))
    faltan=tuple(sorted(k for k in esperados.keys()-observados.keys()))
    # Evidencia de perímetro no vigente: no declarar alcance efectivo.
    capas=[replace(c,vigente=False) if c.nombre=="perimetro" else c for c in ejemplo()]
    return {"deriva":x,"discrepancias":discrepancias,"sin_observacion":faltan,
            "alcance_modelado":evaluar(capas,Estado.DESCONOCIDO)["l4"],
            "universo":len(f["assets"]),"cubiertos":len(s2.cobertura)}


if __name__=="__main__":
    print(json.dumps(ejecutar(),sort_keys=True,ensure_ascii=True))
