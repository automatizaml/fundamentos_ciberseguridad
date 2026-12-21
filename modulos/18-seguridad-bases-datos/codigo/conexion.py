"""Comprobación de contrato de configuración ficticia; nunca conecta."""
BASE={"tls":"verify-full","ca_validada":True,"host_validado":True,"pool_max":5,"timeout_ms":3000,"runtime":"api","secreto":"referencia"}
def revisar(cfg):
    errores=[]
    for k in ("tls","ca_validada","host_validado","runtime","secreto"):
        if type(cfg.get(k)) is not type(BASE[k]) or cfg.get(k)!=BASE[k]:errores.append(k)
    for k,lim in (("pool_max",20),("timeout_ms",10000)):
        v=cfg.get(k)
        if type(v) is not int or not 1<=v<=lim:errores.append(k)
    return errores
def ejemplo():return {"base":revisar(BASE),"defecto":revisar({**BASE,"tls":"require","pool_max":0})}
if __name__=="__main__":print(ejemplo())
