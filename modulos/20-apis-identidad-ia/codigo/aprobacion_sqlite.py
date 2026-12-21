"""Aprobación y efecto simulado transaccional con SQLite real."""
import sqlite3
from aprobacion import huella
def nueva():
    c=sqlite3.connect(":memory:")
    c.executescript("""
    CREATE TABLE aprobaciones(id TEXT PRIMARY KEY,actor TEXT,tenant TEXT,accion TEXT,hash TEXT,version INTEGER,exp INTEGER,usado INTEGER);
    CREATE TABLE efectos(id TEXT PRIMARY KEY REFERENCES aprobaciones(id),estado TEXT);
    """)
    c.execute("PRAGMA foreign_keys=ON")
    with c:c.execute("INSERT INTO aprobaciones VALUES(?,?,?,?,?,?,?,0)",("p1","u1","A","revision",huella({"doc":1}),1,60))
    return c
def consumir(c,id,actor,tenant,accion,args,version,ahora,autorizado):
    if not autorizado:return False
    with c:
        r=c.execute("""UPDATE aprobaciones SET usado=1 WHERE id=? AND actor=? AND tenant=? AND accion=?
        AND hash=? AND version=? AND exp>? AND usado=0""",(id,actor,tenant,accion,huella(args),version,ahora))
        if r.rowcount!=1:return False
        c.execute("INSERT INTO efectos VALUES(?,?)",(id,"REVISION_SOLICITADA"))
        return True
def demo():
    c=nueva()
    try:
        def caso(d,v=1,ok=True):return consumir(c,"p1","u1","A","revision",{"doc":d},v,1,ok)
        cambio=caso(2);vieja=caso(1,2);sin_permiso=caso(1,1,False);bien=caso(1);repetida=caso(1)
        return {"cambio":cambio,"version":vieja,"sin_permiso":sin_permiso,"bien":bien,"repetida":repetida,
                "efectos":c.execute("SELECT count(*) FROM efectos").fetchone()[0]}
    finally:c.close()
if __name__=="__main__":print(demo())
