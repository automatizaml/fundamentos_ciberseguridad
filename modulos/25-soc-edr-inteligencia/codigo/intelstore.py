"""SQLite versionado de inteligencia sintética, no feeds ni conexiones."""
import sqlite3
def store(items):
    db=sqlite3.connect(":memory:")
    try:
        db.execute("CREATE TABLE intel(id TEXT,version INTEGER,revoked INTEGER,PRIMARY KEY(id,version))")
        for id,v,revoked in items:
            if type(v)!=int or v<1 or type(revoked)!=bool:raise ValueError("profile")
            r=db.execute("SELECT revoked FROM intel WHERE id=? AND version=?",(id,v)).fetchone()
            if r is not None and bool(r[0])!=revoked:raise ValueError("conflict")
            with db:db.execute("INSERT OR IGNORE INTO intel VALUES(?,?,?)",(id,v,int(revoked)))
        rows=db.execute("SELECT i.id,i.version,i.revoked FROM intel i JOIN (SELECT id,max(version) v FROM intel GROUP BY id) m ON i.id=m.id AND i.version=m.v ORDER BY i.id").fetchall()
        return {"all_latest":rows,"active":[r[0] for r in rows if not r[2]]}
    finally:db.close()
def demo():return store([("a",1,False),("a",2,True),("b",1,False),("b",1,False)])
if __name__=="__main__":print(demo())
