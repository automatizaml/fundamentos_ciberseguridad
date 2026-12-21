"""EXPLAIN local de SQLite: distingue forma de consulta y dato; no es plan PostgreSQL."""
from modelo import preparar
SQL="SELECT id,titulo FROM documento WHERE tenant=? AND id=?"
def observar(tenant,id):
    c=preparar()
    try:
        plan=c.execute("EXPLAIN QUERY PLAN "+SQL,(tenant,id)).fetchall()
        return {"plan":[row[3] for row in plan],"filas":c.execute(SQL,(tenant,id)).fetchall()}
    finally:c.close()
def ejemplo():return {"A":observar("A",1),"B":observar("B",1)}
if __name__=="__main__":print(ejemplo())
