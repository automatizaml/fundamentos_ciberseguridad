"""Integra mecanismos locales y conserva evidencia de navegador/red no ejecutada."""
from html_seguro import observar
from rico import ejemplo as rico
from csrf import ejemplo as csrf
from peticion import ejemplo as pet
from cors import ejemplo as cors
from egress import ejemplo as egress
from salida import ejemplo as salida
from carga import ejemplo as carga
from archivo_zip import ejemplo as zip_
from cuarentena import ejemplo as cuarentena
from acceso import ejemplo as acceso
from descarga import ejemplo as descarga
from cache import ejemplo as cache
from enlace_temporal import ejemplo as enlace
from api_aula import ejemplo as api
def ejecutar():
    a=api();x=acceso()
    checks={
      "html":observar('Informe <Q1> & cierre')["tags"]==["p"],
      "bloques":rico()=="<strong>Contrato A &amp; B</strong><p>&lt;anexo&gt;</p>",
      "csrf_token":csrf()=={"propio":True,"otra":False,"ausente":False,"revocado":False},
      "contrato_peticion":pet()=={"permitida":True,"otro_origen":False,"sin_token":False,"get":False},
      "cors_modelo":cors()=={"permitido":True,"otro":False,"metodo":False,"header":False},
      "egreso_modelo":egress()["valido"] is not None and egress()["otro"] is None and salida()["redirect"] is False,
      "carga":carga()["estado"]=="CUARENTENA",
      "zip":zip_()["determinista"] and zip_()["invalido"] is None,
      "cuarentena_modelo":cuarentena()["distinto"]=="ARTEFACTO_DISTINTO",
      "objeto":x["propio"] is not None and all(x[k] is None for k in ("otro_tenant","acl","lector_escribe")),
      "descarga":descarga()["status"]==200 and descarga()["ajeno"]==404,
      "cache":cache()["otro"] is None and cache()["restantes"]==1,
      "capacidad":enlace()=={"otro":False,"propio":True,"repetido":False},
      "asgi":a["estados"]==[200,404,403,403,422,422,413,200,200,200,200,200,200,400] and all(a[k] for k in ("intacto","headers","descarga_attachment","cors","cors_ajeno")) and a["B"]["titulo"]=="Contrato B",
    }
    res={k:"PASA_LOCAL" if v else "FALLA" for k,v in checks.items()}
    res.update({k:"NO_EJECUTADO" for k in ("navegador_csp","navegador_csrf_cookies","egreso_dns_tls_real","av_cdr_real","auth_sesion_real","almacen_produccion")})
    return {"controles":res,"locales_pasan":sum(v=="PASA_LOCAL" for v in res.values()),"total":len(res),"gate":"FALLA" if "FALLA" in res.values() else "PENDIENTE"}
def ejemplo():return ejecutar()
if __name__=="__main__":print(ejemplo())
