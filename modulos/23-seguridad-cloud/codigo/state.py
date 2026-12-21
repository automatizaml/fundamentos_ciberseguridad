"""CAS de revisión de estado IaC en SQLite memoria; no remote state."""
import sqlite3
def setup():
    db=sqlite3.connect(":memory:");db.execute("CREATE TABLE state(id INTEGER PRIMARY KEY, serial INTEGER, value TEXT)");db.execute("INSERT INTO state VALUES(1,0,'baseline')");db.commit();return db
def update(db,expected,new,approved):
    if new not in {"baseline","hardened"}:return False
    try:
        with db:
            if not approved:raise ValueError("approval")
            c=db.execute("UPDATE state SET serial=serial+1,value=? WHERE id=1 AND serial=?",(new,expected))
            if c.rowcount!=1:raise ValueError("stale")
        return True
    except ValueError:return False
def read(db):return db.execute("SELECT serial,value FROM state WHERE id=1").fetchone()
def demo():
    db=setup()
    try:
        a=not update(db,0,"hardened",False) and read(db)==(0,"baseline");b=update(db,0,"hardened",True)
        return {"sin_aprobacion":a,"ok":b,"stale":not update(db,0,"baseline",True),"serial":read(db)[0]}
    finally:db.close()
if __name__=="__main__":print(demo())
