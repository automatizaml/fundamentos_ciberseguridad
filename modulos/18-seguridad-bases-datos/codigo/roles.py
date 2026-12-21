"""Modelo acotado de privilegios; no simula todas las ACL de PostgreSQL."""
ROLES={"owner":{"ddl","select","insert","update","delete","truncate","grant"},
       "api":{"select","insert","update"},"reporte":{"select"},"worker":{"select"},"migracion":{"ddl"}}
ATRIBUTOS={"api":(False,False,False),"reporte":(False,False,False),"worker":(False,False,False)}
def permite(rol,privilegio):return privilegio in ROLES.get(rol,set())
def revisar(runtime,attrs):
    if runtime not in ATRIBUTOS or type(attrs) is not tuple or len(attrs)!=3 or any(type(v) is not bool for v in attrs):return False
    return not any(attrs) and not any(permite(runtime,p) for p in ("ddl","grant","truncate"))
def ejemplo():return {"api_select":permite("api","select"),"api_ddl":permite("api","ddl"),"runtime_minimo":revisar("api",(False,False,False))}
if __name__=="__main__":print(ejemplo())
