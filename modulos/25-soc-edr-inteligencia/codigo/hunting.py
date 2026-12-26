"""Consulta SQL acotada sobre eventos sintéticos, sin I/O de red."""
import sqlite3
ROWS=[("lab-a","tenant-a",100,"permission_change","unapproved"),("lab-a","tenant-a",130,"document_read","denied"),("lab-a","tenant-b",140,"document_read","success"),("lab-b","tenant-b",150,"permission_change","approved")]
def hunt(tenant,start,end):
    if end<start or end-start>3600:raise ValueError("window")
    db=sqlite3.connect(":memory:")
    try:
        db.execute("CREATE TABLE events(host TEXT,tenant TEXT,t INTEGER,action TEXT,outcome TEXT)")
        db.executemany("INSERT INTO events VALUES(?,?,?,?,?)",ROWS)
        return db.execute("SELECT action,outcome,count(*) FROM events WHERE tenant=? AND t BETWEEN ? AND ? GROUP BY action,outcome ORDER BY action,outcome",(tenant,start,end)).fetchall()
    finally:db.close()
def demo():return {"a":hunt("tenant-a",90,160),"b":hunt("tenant-b",90,160),"missing":hunt("tenant-x",90,160)}
if __name__=="__main__":print(demo())
