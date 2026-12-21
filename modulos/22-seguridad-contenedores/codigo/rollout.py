"""CAS de digest aprobado en SQLite memoria, transacción real y rollback de fixture."""
import sqlite3
from oci import digest
A=digest(b"a");B=digest(b"b")
def setup():
    db=sqlite3.connect(":memory:");db.execute("CREATE TABLE deploy (id INTEGER PRIMARY KEY CHECK(id=1), digest TEXT, revision INTEGER)");db.execute("INSERT INTO deploy VALUES(1,?,0)",(A,));db.commit();return db
def promote(db,expected,new,revision,health):
    if new not in (A,B) or expected not in (A,B):return False
    try:
        with db:
            cur=db.execute("UPDATE deploy SET digest=?,revision=revision+1 WHERE id=1 AND digest=? AND revision=?",(new,expected,revision))
            if cur.rowcount!=1 or not health:raise ValueError("abort")
        return True
    except ValueError:return False
def row(db):return db.execute("SELECT digest,revision FROM deploy").fetchone()
def demo():
    db=setup()
    try:
        aborted=not promote(db,A,B,0,False) and row(db)==(A,0)
        ok=promote(db,A,B,0,True)
        stale=not promote(db,A,B,0,True)
        return {"rollback":aborted,"promovido":ok,"stale_rechazado":stale,"revision":row(db)[1]}
    finally:db.close()
if __name__=="__main__":print(demo())
