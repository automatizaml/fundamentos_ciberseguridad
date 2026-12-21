"""Contrato de atributos de cookie: etiqueta sintética, no cookie de autenticación."""
BASE={"nombre":"__Host-sesion","secure":True,"http_only":True,"same_site":"Lax","path":"/","domain":None,"max_age":900}
def revisar(cfg):
    fallas=[]
    for k in ("nombre","secure","http_only","same_site","path","domain"):
        if type(cfg.get(k)) is not type(BASE[k]) or cfg.get(k)!=BASE[k]:fallas.append(k)
    m=cfg.get("max_age")
    if type(m) is not int or not 1<=m<=900:fallas.append("max_age")
    return fallas
def ejemplo():return {"base":revisar(BASE),"defecto":revisar({**BASE,"secure":False,"domain":"lab.test"})}
if __name__=="__main__":print(ejemplo())
