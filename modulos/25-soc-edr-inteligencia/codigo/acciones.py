"""Ledger SQLite real de propuestas: CAS por versión, no controla endpoints."""
import sqlite3
def demo_steps(commands):
    db=sqlite3.connect(":memory:")
    try:
        db.execute("CREATE TABLE proposals(id TEXT PRIMARY KEY,version INT,state TEXT)")
        db.execute("INSERT INTO proposals VALUES('p1',1,'PROPOSED')")
        allowed={("PROPOSED","APPROVED"),("APPROVED","SIMULATED"),("SIMULATED","REVIEWED")}
        out=[]
        for expected,old,new in commands:
            if (old,new) not in allowed:out.append("INVALID");continue
            with db:r=db.execute("UPDATE proposals SET version=version+1,state=? WHERE id='p1' AND version=? AND state=?",(new,expected,old))
            out.append("UPDATED" if r.rowcount==1 else "STALE")
        return {"steps":out,"final":db.execute("SELECT version,state FROM proposals").fetchone()}
    finally:db.close()
def demo():return demo_steps([(1,"PROPOSED","APPROVED"),(1,"PROPOSED","APPROVED"),(2,"APPROVED","SIMULATED"),(3,"SIMULATED","REVIEWED")])
if __name__=="__main__":print(demo())
