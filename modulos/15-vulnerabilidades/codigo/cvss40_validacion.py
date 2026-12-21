"""Contraste offline de resultados precomputados por la referencia FIRST."""
import argparse,json
from decimal import Decimal as D
from pathlib import Path
from cvss40 import analizar
from cvss40_puntuacion import cargar_tablas,calcular

FIXTURE=Path(__file__).resolve().parents[1]/"fixtures/cvss40_referencia.json"

def validar(datos):
    casos=json.loads(FIXTURE.read_text())["casos"]
    tabla=cargar_tablas(datos)
    comparaciones=[]
    for c in casos:
        z=calcular(c["vector"],tabla)
        coincide=(z["macro"]==c["macro"] and z["score"]==D(c["score"]))
        if "score_decimal" in c:coincide=coincide and z["score_decimal"]==D(c["score_decimal"])
        comparaciones.append({"id":c["id"],"tipo":analizar(c["vector"])["tipo"],
                             "macro":z["macro"],"score":str(z["score"]),
                             "score_decimal":str(z["score_decimal"]),"coincide":coincide})
    return {"total":len(comparaciones),"coinciden":sum(c["coincide"] for c in comparaciones),
            "casos":comparaciones}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--datos",required=True,type=Path,help="Tablas externas exactas, sin ejecución de JavaScript")
    args=p.parse_args()
    r=validar(args.datos)
    print(json.dumps(r,ensure_ascii=False,indent=2))
    if r["total"]!=r["coinciden"]:raise SystemExit(1)
if __name__=="__main__":main()
