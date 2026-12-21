"""SQL fijo y valores enlazados DB-API. No ejecuta SQL construido por entradas."""
from modelo import preparar
SQL="SELECT id,titulo FROM documento WHERE tenant=? AND titulo=? ORDER BY id"
def buscar(c,tenant,titulo):
    if tenant not in ("A","B") or not isinstance(titulo,str) or not 1<=len(titulo)<=80:
        raise ValueError("entrada")
    return c.execute(SQL,(tenant,titulo)).fetchall()
def ejemplo():
    c=preparar()
    try:return {"apostrofe":buscar(c,"A","O'Reilly y Cía"),"otro":buscar(c,"B","O'Reilly y Cía")}
    finally:c.close()
if __name__=="__main__":print(ejemplo())
