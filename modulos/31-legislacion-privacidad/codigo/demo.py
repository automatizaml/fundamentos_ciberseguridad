"""CLI de fixtures cerrados; no permite rutas de usuario ni red."""
import argparse,json
from pathlib import Path
import privacidad as p
import regulacion as r
import evidencia as e

FIXTURES=json.loads((Path(__file__).resolve().parents[1]/"fixtures/casos.json").read_text())
FUNCIONES={f.__name__:f for f in (
    p.calendario,p.aplicabilidad,p.clasificacion,p.roles,p.licitud,p.consentimiento,p.minimizacion,
    p.derechos_plazos,p.exportacion,p.workflow,p.retencion,p.restore_privacidad,p.impacto,p.privacidad_defecto,
    p.acceso,p.seudonimo,p.logs,p.agregacion,p.contrato,p.transferencia,r.brecha,r.anci_alcance,r.significancia,
    r.relojes,r.rutas,r.alcance,e.custodia,e.documento,e.desafio,e.lote,e.dt,e.supresion,e.rag,e.gate)}
def run(lab):
    f=FIXTURES[lab]
    return [{"caso":i+1,"resultado":FUNCIONES[f["funcion"]](*c["argumentos"]),"esperado":c["esperado"]}
            for i,c in enumerate(f["casos"])]
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lab",choices=["all",*FIXTURES])
    args=parser.parse_args()
    salida={k:run(k) for k in FIXTURES} if args.lab=="all" else run(args.lab)
    print(json.dumps(salida,indent=2,ensure_ascii=False))
if __name__=="__main__":
    main()
