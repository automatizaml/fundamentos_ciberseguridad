"""Modelo de contrato CORS de dos endpoints; no implementa navegador."""
ORIGEN="https://portal.lab.test"
METODOS={"GET","POST"}
HEADERS={"content-type","x-csrf-token"}
def preflight(origen,metodo,headers):
    if origen!=ORIGEN or not isinstance(metodo,str) or metodo not in METODOS or type(headers) is not tuple:return {}
    if any(not isinstance(x,str) or x.lower() not in HEADERS for x in headers):return {}
    return {"Access-Control-Allow-Origin":ORIGEN,"Access-Control-Allow-Credentials":"true",
      "Access-Control-Allow-Methods":"GET, POST","Access-Control-Allow-Headers":"Content-Type, X-CSRF-Token","Vary":"Origin, Access-Control-Request-Method, Access-Control-Request-Headers"}
def ejemplo():return {"permitido":bool(preflight(ORIGEN,"POST",("Content-Type","X-CSRF-Token"))),
 "otro":bool(preflight("https://otro.lab.test","POST",())),"metodo":bool(preflight(ORIGEN,"DELETE",())),"header":bool(preflight(ORIGEN,"POST",("X-Desconocida",)))}
if __name__=="__main__":print(ejemplo())
