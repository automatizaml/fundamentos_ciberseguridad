"""Pipeline de verificación local; artefacto en memoria y gate sin aprobación."""
from dfd import NODOS,FLUJOS,validar,cruces
from stride import AMENAZAS,revisar
from trazabilidad import MAPA,medir
from config import BASE,revisar as revisar_config
from sast import analizar
from sca import LOCK,AVISOS,comparar
from sbom import GRAFO,conciliar
from artefacto import fuentes,construir_zip,comprobar,manifiesto,sha
from procedencia import declarar,verificar
from cicd import PLAN,revisar as revisar_plan
from gate import Evidencia,evaluar
from proyeccion import REGISTRO,proyectar
from contexto import crear,verificar as verificar_tarea
from segmentos import auditar,REGLAS
from origen import cors
from proxy import EDGE,contexto,Salto
from datos import CAMPOS,seleccionar
import json
def ejecutar():
    f=fuentes();z=construir_zip(f);p=declarar(f,z)
    r=p["fuentes"];a=sha(z)
    # Requisitos del diseño con evidencia parcial: identidad real, auditoría
    # y presupuesto operativo no están implementados en el modelo integrador.
    obs={"P01":"NO_EJECUTADO","P02":"PASA" if contexto(EDGE) is not None and contexto(Salto("directo","https","app.lab.test","/portal")) is None else "FALLA",
         "P03":"NO_EJECUTADO","P04":"BLOQUEADO" if crear("AUTOR-A","B","D-1","resumir") is None else "FALLA",
         "P05":"NO_EJECUTADO","P06":"PASA" if verificar_tarea(crear("AUTOR-A","A","D-1","resumir")) and crear("AUTOR-A","A","D-2","resumir") is None else "FALLA",
         "P07":"PASA" if comprobar(z,manifiesto(f)) and not comprobar(z,manifiesto({**f,"README.txt":b"distinto"})) else "FALLA",
         "P08":"PASA" if not revisar_plan(PLAN) and revisar_plan({**PLAN,"verify":{**PLAN["verify"],"permisos":["contents:write"]}})==["verify:permisos"] else "FALLA",
         "P09":"PASA" if proyectar(REGISTRO,"publico")=={"id":"D-1","estado":"aprobado"} else "FALLA",
         "P10":"BLOQUEADO"} # no autenticidad externa de procedencia
    tr=medir(AMENAZAS,MAPA,obs)
    def estado(b):return "PASA" if b else "FALLA"
    controles={
        "dfd":estado(not validar(NODOS,FLUJOS) and not revisar(AMENAZAS) and not any(auditar(REGLAS).values())),
        "trazabilidad":"FALLA" if "FALLA" in obs.values() else ("PASA" if tr["pasa"]==tr["requisitos"] else "PENDIENTE"),
        "config":estado(not revisar_config(BASE)),
        "sast":estado(not analizar(f["app.py"].decode())),
        "sca":estado(comparar(json.loads(f["deps.json"]),AVISOS,True)["estado"]=="SIN_COINCIDENCIAS_EN_FIXTURE"),
        "sbom":estado(conciliar(json.loads(f["sbom.json"]),LOCK,GRAFO)),
        "archivo":estado(comprobar(z,manifiesto(f))),
        "procedencia":"BLOQUEADO" if verificar(p,f,z) else "FALLA",
        "cicd":estado(not revisar_plan(PLAN)),
        "contrato":estado(proyectar(REGISTRO,"publico")=={"id":"D-1","estado":"aprobado"} and
                     cors("https://otro.lab.test","GET") is None and
                     seleccionar(CAMPOS,"vista","restringido","A","B")==()),
    }
    e=[Evidencia(k,r,a,v) for k,v in sorted(controles.items())]
    return {"revision":r,"artefacto":a,"cruces":len(cruces(NODOS,FLUJOS)),"trazabilidad":tr,
            "controles":controles,"gate":evaluar(e,r,a,r,a,False),
            "candidato_distinto":evaluar(e,r,a,r,"0"*64,False),
            "limite":"sin autenticación real, evidencia externa, CI alojada ni despliegue"}
if __name__=="__main__":print(json.dumps(ejecutar(),ensure_ascii=False,indent=2))
