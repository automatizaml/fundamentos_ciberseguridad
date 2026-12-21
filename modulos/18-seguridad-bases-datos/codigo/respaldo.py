"""Copia SQLite real en memoria; prueba de restauración lógica, no PITR."""
import sqlite3
from modelo import preparar
def verificar(c):
    return (c.execute("PRAGMA integrity_check").fetchone()==("ok",)
        and not c.execute("PRAGMA foreign_key_check").fetchall()
        and c.execute("SELECT tenant,COUNT(*) FROM documento GROUP BY tenant ORDER BY tenant").fetchall()==[("A",3),("B",2)]
        and c.execute("SELECT titulo FROM documento WHERE tenant='A' AND id=1").fetchone()==("O'Reilly y Cía",))
def ejemplo():
    c=preparar();r=sqlite3.connect(":memory:")
    try:
        c.backup(r);r.execute("PRAGMA foreign_keys=ON")
        antes=verificar(r);c.execute("UPDATE documento SET titulo='Cambio local' WHERE tenant='A' AND id=1")
        return {"restaurado":antes,"origen_cambio":not verificar(c),"copia_independiente":verificar(r)}
    finally:
        r.close();c.close()
if __name__=="__main__":print(ejemplo())
