"""FK compuesta y unicidad real del esquema SQLite, sin operaciones externas."""
import sqlite3
from modelo import preparar
def agregar(c,tenant,doc,id):
    try:
        c.execute("INSERT INTO fragmento(tenant,documento_id,id,texto) VALUES(?,?,?,?)",(tenant,doc,id,"texto sintético"))
        return "PASA"
    except sqlite3.IntegrityError:return "DENEGADO"
def ejemplo():
    c=preparar()
    try:return {"valido":agregar(c,"A",1,2),"referencia_cruzada":agregar(c,"A",4,1),
                "duplicado":agregar(c,"B",1,1),"integridad":c.execute("PRAGMA foreign_key_check").fetchall()}
    finally:c.close()
if __name__=="__main__":print(ejemplo())
