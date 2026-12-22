"""SQLite real: normalización y consultas parametrizadas por tenant."""
import sqlite3
ROWS=[("tenant-a","evt-1","denied","api"),("tenant-b","evt-2","success","api"),("tenant-a","evt-3","denied","auth")]
def query(tenant):
    db=sqlite3.connect(":memory:")
    try:
        db.execute("CREATE TABLE e(tenant TEXT,id TEXT,outcome TEXT,source TEXT)")
        db.executemany("INSERT INTO e VALUES(?,?,?,?)",ROWS)
        return db.execute("SELECT source,count(*) FROM e WHERE tenant=? AND outcome=? GROUP BY source ORDER BY source",(tenant,"denied")).fetchall()
    finally:db.close()
def demo():return {"a":query("tenant-a"),"b":query("tenant-b"),"unknown":query("tenant-x")}
if __name__=="__main__":print(demo())
