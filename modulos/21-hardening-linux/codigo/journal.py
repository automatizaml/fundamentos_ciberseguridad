"""Lee sólo objetos sintéticos tipo journal JSON, proyecta y clasifica."""
import json
EVENTOS=[
 {"__REALTIME_TIMESTAMP":"1000000","_SYSTEMD_UNIT":"api-aula.service","PRIORITY":"6","MESSAGE":"fixture listo"},
 {"__REALTIME_TIMESTAMP":"1500000","_SYSTEMD_UNIT":"api-aula.service","PRIORITY":"3","MESSAGE":"fixture error"},
 {"__REALTIME_TIMESTAMP":"2000000","_SYSTEMD_UNIT":"otro.service","PRIORITY":"3","MESSAGE":"dato omitido"}]
def resumen(eventos):
    salida=[]
    for e in eventos:
        if e.get("_SYSTEMD_UNIT")!="api-aula.service":continue
        try:p=int(e["PRIORITY"]);t=int(e["__REALTIME_TIMESTAMP"])
        except (KeyError,TypeError,ValueError):continue
        if not 0<=p<=7 or t<0:continue
        salida.append({"unidad":"api-aula.service","prioridad":p,"epoch_us":t})
    return salida
def demo():
    r=resumen(EVENTOS)
    return {"eventos":r,"errores":sum(x["prioridad"]<=3 for x in r),"mensaje_incluido":any("MESSAGE" in x for x in r)}
if __name__=="__main__":print(demo())
