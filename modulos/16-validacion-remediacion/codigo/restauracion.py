"""Backup/restore SQLite entre conexiones de memoria propias."""
import sqlite3
from repositorio import preparar,huella_estado,buscar
def copiar(origen):
    dst=sqlite3.connect(":memory:",isolation_level=None)
    try:
        origen.backup(dst)
        dst.execute("PRAGMA foreign_keys=ON")
        return dst
    except BaseException:
        dst.close()
        raise
def comprobar(c):
    ok=c.execute("PRAGMA integrity_check").fetchall()==[("ok",)]
    fk=c.execute("PRAGMA foreign_key_check").fetchall()==[]
    return ok and fk
def ejemplo():
    origen=preparar();copia=copiar(origen)
    try:
        previo=huella_estado(copia)
        origen.execute("UPDATE documento SET estado='revision',version=2 WHERE tenant='A' AND id='D-1'")
        return {"integridad":comprobar(copia),"copia_conserva":huella_estado(copia)==previo,
                "difiere_origen":huella_estado(origen)!=previo,"aislamiento":buscar(copia,"A","D-2") is None}
    finally:origen.close();copia.close()
if __name__=="__main__":print(ejemplo())
