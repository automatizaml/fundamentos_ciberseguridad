"""Contrato declarativo de funciones con privilegios; no ejecuta PostgreSQL."""
BASE={"mode":"invoker","schemas":("pg_catalog","app","pg_temp"),"writable":(),"public_execute":False,"owner":"app_owner"}
def revisar(cfg):
    fallos=[]
    if cfg.get("mode") not in ("invoker","definer"):fallos.append("modo")
    if cfg.get("schemas")!=BASE["schemas"] or cfg.get("writable")!=():fallos.append("search_path")
    if cfg.get("public_execute") is not False:fallos.append("public")
    if cfg.get("owner")!=BASE["owner"]:fallos.append("owner")
    return fallos
def ejemplo():return {"base":revisar(BASE),"abierto":revisar({**BASE,"public_execute":True,"writable":("app",)})}
if __name__=="__main__":print(ejemplo())
