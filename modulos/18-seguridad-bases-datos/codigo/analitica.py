"""Agregación con alcance; supresión simple de grupos pequeños no garantiza anonimato."""
from modelo import preparar
from identidad import autorizado,resolver
def resumen(c,actor,minimo):
    if type(minimo) is not int or minimo<1:raise ValueError("umbral")
    if not autorizado(actor,"leer",getattr(actor,"tenant",None)):raise PermissionError("ámbito")
    return c.execute("SELECT estado,COUNT(*) FROM documento WHERE tenant=? GROUP BY estado HAVING COUNT(*)>=? ORDER BY estado",(actor.tenant,minimo)).fetchall()
def ejemplo():
    c=preparar()
    try:return {"A":resumen(c,resolver("ana","A"),2),"B":resumen(c,resolver("bea","B"),2)}
    finally:c.close()
if __name__=="__main__":print(ejemplo())
