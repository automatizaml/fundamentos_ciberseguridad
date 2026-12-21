"""SQLite real, en memoria, identidades y claves compuestas por tenant."""
import sqlite3
from permisos import Recurso
DDL="""
CREATE TABLE tenant(id TEXT PRIMARY KEY NOT NULL);
CREATE TABLE identidad(tenant TEXT NOT NULL,id TEXT NOT NULL,
 PRIMARY KEY(tenant,id),FOREIGN KEY(tenant) REFERENCES tenant(id));
CREATE TABLE documento(tenant TEXT NOT NULL,id TEXT NOT NULL,
 propietario TEXT NOT NULL, titulo TEXT NOT NULL,
 estado TEXT NOT NULL CHECK(estado IN ('borrador','revision','aprobado','archivado')),
 version INTEGER NOT NULL CHECK(typeof(version)='integer' AND version>=1),
 PRIMARY KEY(tenant,id),FOREIGN KEY(tenant,propietario) REFERENCES identidad(tenant,id));
CREATE TABLE evento(seq INTEGER PRIMARY KEY, tenant TEXT NOT NULL,
 actor TEXT NOT NULL, correlacion TEXT NOT NULL, payload TEXT NOT NULL,
 FOREIGN KEY(tenant,actor) REFERENCES identidad(tenant,id));
"""
def preparar():
    c=sqlite3.connect(":memory:",isolation_level=None)
    c.execute("PRAGMA foreign_keys=ON")
    c.executescript(DDL)
    c.executemany("INSERT INTO tenant VALUES(?)",[("A",),("B",)])
    c.executemany("INSERT INTO identidad VALUES(?,?)",
                  [("A","ANA"),("A","BETO"),("A","CLARA"),("A","ELI"),("B","DANI")])
    c.executemany("INSERT INTO documento VALUES(?,?,?,?,?,?)",
                  [("A","D-1","ANA","Informe A","borrador",1),
                   ("B","D-1","DANI","Informe B","aprobado",1),
                   ("B","D-2","DANI","Informe B2","borrador",1)])
    return c
def buscar(c,tenant,id):
    x=c.execute("SELECT id,tenant,propietario,estado,titulo,version FROM documento WHERE tenant=? AND id=?",(tenant,id)).fetchone()
    return None if x is None else (Recurso(*x[:4]),x[4],x[5])
def actualizar(c,r,version,destino):
    cur=c.execute("UPDATE documento SET estado=?,version=version+1 WHERE tenant=? AND id=? AND estado=? AND version=?",
                  (destino,r.tenant,r.id,r.estado,version))
    return cur.rowcount==1
def huella_estado(c):
    # Estado lógico ordenado, usado por el oráculo; no contiene datos reales.
    return tuple(c.execute("SELECT tenant,id,propietario,titulo,estado,version FROM documento ORDER BY tenant,id"))
def ejemplo():
    c=preparar()
    try:return {"A":buscar(c,"A","D-1")[1],"B":buscar(c,"B","D-1")[1],"ausente":buscar(c,"A","D-2")}
    finally:c.close()
if __name__=="__main__":print(ejemplo())
