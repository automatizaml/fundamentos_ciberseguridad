"""Proyección SQL fija; vista SQLite no es frontera de permisos."""
from modelo import preparar
def ejemplo():
    c=preparar()
    try:
        c.execute("CREATE VIEW resumen AS SELECT tenant,id,estado FROM documento")
        cur=c.execute("SELECT id,estado FROM resumen WHERE tenant=? ORDER BY id",("A",))
        return {"columnas":[d[0] for d in cur.description],"filas":cur.fetchall()}
    finally:c.close()
if __name__=="__main__":print(ejemplo())
