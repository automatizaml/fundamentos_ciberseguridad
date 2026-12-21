"""LIKE literal: trata %, _ y el carácter de escape como datos."""
from modelo import preparar
def patron(s):
    if not isinstance(s,str) or not 1<=len(s)<=40:raise ValueError("búsqueda")
    return "%"+s.replace("!","!!").replace("%","!%").replace("_","!_")+"%"
def buscar(c,tenant,s):
    if tenant not in ("A","B"):raise ValueError("tenant")
    return c.execute("SELECT id,titulo FROM documento WHERE tenant=? AND titulo LIKE ? ESCAPE '!' ORDER BY id",
                     (tenant,patron(s))).fetchall()
def ejemplo():
    c=preparar()
    try:return {"porcentaje":buscar(c,"A","%"),"guion":buscar(c,"A","_"),"plan":buscar(c,"B","Plan")}
    finally:c.close()
if __name__=="__main__":print(ejemplo())
