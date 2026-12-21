"""Contrato conservador para una sola operación mutadora del portal."""
ORIGEN="https://portal.lab.test"
def autorizar(metodo,origen,fetch_site,tipo,token_ok):
    return (metodo=="POST" and origen==ORIGEN and fetch_site in ("same-origin",None) and
            tipo=="application/json" and token_ok is True)
def ejemplo():return {"permitida":autorizar("POST",ORIGEN,"same-origin","application/json",True),
 "otro_origen":autorizar("POST","https://api.lab.test","cross-site","application/json",True),
 "sin_token":autorizar("POST",ORIGEN,"same-origin","application/json",False),
 "get":autorizar("GET",ORIGEN,"same-origin","application/json",True)}
if __name__=="__main__":print(ejemplo())
