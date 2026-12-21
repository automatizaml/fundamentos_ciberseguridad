"""Evidencias locales y separación estricta de controles PostgreSQL no ejecutados."""
from modelo import preparar
from parametros import buscar
from dinamica import listar
from identidad import resolver
from orm import Repositorio
from restricciones import agregar
from transacciones import firmar,estado
from concurrencia import ejecutar as carrera
from respaldo import ejemplo as respaldo
from rag import recuperar
from pool import ejemplo as pool
from conexion import revisar,BASE
def ejecutar():
    c=preparar()
    try:
        a=resolver("ana","A");b=resolver("bea","B");r=Repositorio(c)
        controles={
          "parametros":buscar(c,"A","O'Reilly y Cía")==[(1,"O'Reilly y Cía")] and buscar(c,"B","O'Reilly y Cía")==[],
          "estructura":len(listar(c,"A","id","asc",2))==2,
          "alcance":r.obtener(a,4) is None and r.obtener(b,4)["id"]==4,
          "fk_compuesta":agregar(c,"A",4,1)=="DENEGADO",
          "firma":firmar(c,a,1,1)=="PASA" and estado(c,"B",1)==("borrador",1) and firmar(c,a,1,1)=="NO_APLICADO",
          "cas":carrera()["actualizaciones"]==[1,0],
          "respaldo":all(respaldo().values()),
          "rag":all(d in (1,2) for d,i,s in recuperar(c,a,"seguridad presupuesto",5)),
          "pool_modelo":pool()["entre"] is None and pool()["final"] is None,
          "config_modelo":revisar(BASE)==[],
        }
        res={k:"PASA_LOCAL" if v else "FALLA" for k,v in controles.items()}
        res.update({"rls_postgresql":"NO_EJECUTADO","roles_postgresql":"NO_EJECUTADO","tls_hba":"NO_EJECUTADO","pool_real":"NO_EJECUTADO","pitr":"NO_EJECUTADO"})
        return {"controles":res,"locales_pasan":sum(v=="PASA_LOCAL" for v in res.values()),"total":len(res),"gate":"FALLA" if "FALLA" in res.values() else "PENDIENTE"}
    finally:c.close()
def ejemplo():return ejecutar()
if __name__=="__main__":print(ejemplo())
