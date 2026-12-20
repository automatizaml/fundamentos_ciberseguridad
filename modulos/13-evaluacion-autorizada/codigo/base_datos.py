"""SQLite real en memoria: verificar aislamiento y ausencia de efectos."""
import sqlite3
from oraculos import Observacion, evaluar


def crear():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE expediente (tenant TEXT NOT NULL, id TEXT NOT NULL, texto TEXT NOT NULL, PRIMARY KEY(tenant,id))")
    with db:
        db.executemany("INSERT INTO expediente VALUES (?,?,?)",
                       [("LAB-A","D1","ficticio-a"),("LAB-B","D1","ficticio-b"), ("LAB-B","D2","ficticio-b2")])
    return db


def editar(db, tenant, expediente, texto):
    # La identidad es un parámetro de fixture, no un mecanismo de autenticación.
    with db:
        c = db.execute("UPDATE expediente SET texto=? WHERE tenant=? AND id=?",
                       (texto, tenant, expediente))
    return c.rowcount


def vista(db):
    return tuple(db.execute("SELECT tenant,id,texto FROM expediente ORDER BY tenant,id"))


def demo():
    db = crear()
    try:
        antes = vista(db)
        # El fixture autoriza LAB-A a editar solo su propio D1.
        n = editar(db, "LAB-A", "D1", "aula-editado")
        despues = vista(db)
        otro_sin_cambio = antes[1:] == despues[1:]
        positivo = evaluar(Observacion(True, True, 200, 0, n, True), True, 1)
        # ID D2 existe en B, no en tenant A: denegación semántica modelada por servicio.
        n2 = editar(db, "LAB-A", "D2", "aula-otro")
        igual = vista(db) == despues
        negativo = evaluar(Observacion(True, True, 403 if n2 == 0 else 200, 0, n2, True), False, 0)
        return positivo.value, negativo.value, otro_sin_cambio, igual
    finally:
        db.close()


if __name__ == "__main__":
    print(demo())
