"""Política declarativa de conexiones directas; sin red real."""
from dfd import FLUJOS,NODOS
NOMBRES=frozenset(n.id for n in NODOS)
REGLAS=frozenset((f.origen,f.destino,f.canal) for f in FLUJOS)
def permitido(a,b,canal,reglas=REGLAS):
    return a in NOMBRES and b in NOMBRES and a!=b and (a,b,canal) in reglas
def auditar(reglas):
    reglas=set(reglas)
    return {"faltantes":sorted(REGLAS-reglas),"sobrantes":sorted(reglas-REGLAS)}
def ejemplo():return {"web_api":permitido("web","api","https"),
                       "browser_db":permitido("browser","db","sql-tls"),
                       "reversa":permitido("api","web","https"),"auditoria":auditar(REGLAS)}
if __name__=="__main__":print(ejemplo())
