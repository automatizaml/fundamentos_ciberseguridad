"""Outbox SQLite: cola duradera local con ACK, límite y reintento explícito."""
import sqlite3,tempfile
from pathlib import Path
class Queue:
    def __init__(self,path,limit=3):
        self.db=sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS q(id TEXT PRIMARY KEY,payload TEXT NOT NULL)")
        self.limit=limit
    def put(self,id,payload):
        with self.db:
            previous=self.db.execute("SELECT payload FROM q WHERE id=?",(id,)).fetchone()
            if previous:return "DUPLICATE" if previous[0]==payload else "CONFLICT"
            if self.db.execute("SELECT count(*) FROM q").fetchone()[0]>=self.limit:return "FULL"
            self.db.execute("INSERT INTO q VALUES(?,?)",(id,payload))
        return "ACCEPT"
    def pending(self):return self.db.execute("SELECT id,payload FROM q ORDER BY rowid").fetchall()
    def ack(self,id):
        with self.db:return self.db.execute("DELETE FROM q WHERE id=?",(id,)).rowcount==1
    def close(self):self.db.close()
def demo():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"queue.db";q=Queue(p,2)
        q.put("a","uno");q.put("b","dos");full=q.put("c","tres");q.close()
        q=Queue(p,2)
        try:
            replay=q.pending();ack=q.ack("a")
            return {"full":full,"replay":replay,"ack":ack,"restante":q.pending()}
        finally:q.close()
if __name__=="__main__":print(demo())
