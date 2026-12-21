"""Orden sólo mediante fragmentos fijos. Valores siempre enlazados."""
from modelo import preparar
ORDEN={"id":"id","titulo":"titulo","version":"version"}
DIRECCION={"asc":"ASC","desc":"DESC"}
def construir(tenant,orden,direccion,limite):
    if tenant not in ("A","B") or not isinstance(orden,str) or orden not in ORDEN or not isinstance(direccion,str) or direccion not in DIRECCION or type(limite) is not int or not 1<=limite<=20:
        raise ValueError("opción")
    return ("SELECT id,titulo,version FROM documento WHERE tenant=? ORDER BY "+
            ORDEN[orden]+" "+DIRECCION[direccion]+",id ASC LIMIT ?",(tenant,limite))
def listar(c,*args):
    sql,params=construir(*args);return c.execute(sql,params).fetchall()
def ejemplo():
    c=preparar()
    try:return {"consulta":construir("A","version","desc",2),"filas":listar(c,"A","version","desc",2)}
    finally:c.close()
if __name__=="__main__":print(ejemplo())
