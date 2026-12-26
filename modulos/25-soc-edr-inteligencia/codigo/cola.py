"""Cola SQLite local de casos. Transacción IMMEDIATE, claim idempotente por CAS."""
import sqlite3,tempfile
from pathlib import Path
class Queue:
    def __init__(self,path):
        self.db=sqlite3.connect(path,isolation_level=None)
        self.db.execute("CREATE TABLE IF NOT EXISTS cases(id TEXT PRIMARY KEY, p INTEGER NOT NULL, seq INTEGER NOT NULL, owner TEXT)")
    def add(self,id,p,seq):
        if type(p)!=int or not 1<=p<=4 or type(seq)!=int or seq<0:raise ValueError("domain")
        r=self.db.execute("INSERT OR IGNORE INTO cases VALUES(?,?,?,NULL)",(id,p,seq))
        return r.rowcount==1
    def claim(self,owner):
        if not owner:raise ValueError("owner")
        self.db.execute("BEGIN IMMEDIATE")
        try:
            row=self.db.execute("SELECT id FROM cases WHERE owner IS NULL ORDER BY p,seq,id LIMIT 1").fetchone()
            if row:self.db.execute("UPDATE cases SET owner=? WHERE id=? AND owner IS NULL",(owner,row[0]))
            self.db.execute("COMMIT")
            return row[0] if row else None
        except BaseException:
            self.db.execute("ROLLBACK");raise
    def close(self):self.db.close()
def demo():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"q.db";a=Queue(p);b=Queue(p)
        try:
            a.add("low",4,1);a.add("urgent",1,2);dup=b.add("urgent",2,3)
            return {"duplicate_accepted":dup,"first":a.claim("analyst-a"),"second":b.claim("analyst-b"),"empty":b.claim("analyst-b")}
        finally:a.close();b.close()
if __name__=="__main__":print(demo())
