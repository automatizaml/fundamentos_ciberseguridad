"""SQLite real: commit atómico, dedup y conflicto conservado como contador."""
import sqlite3
def init(conn):
    conn.executescript("""CREATE TABLE IF NOT EXISTS events (tenant TEXT NOT NULL, id TEXT NOT NULL, hash TEXT NOT NULL, t TEXT NOT NULL, kind TEXT NOT NULL, outcome TEXT NOT NULL, asset TEXT NOT NULL, PRIMARY KEY(tenant,id));
    CREATE TABLE IF NOT EXISTS conflicts (tenant TEXT NOT NULL,id TEXT NOT NULL,old_hash TEXT NOT NULL,new_hash TEXT NOT NULL,PRIMARY KEY(tenant,id,new_hash));""")
def insert(conn,e):
    with conn:
        old=conn.execute("SELECT hash FROM events WHERE tenant=? AND id=?",(e["tenant"],e["id"])).fetchone()
        if old:
            if old[0]==e["payload_hash"]: return "DUPLICATE"
            conn.execute("INSERT OR IGNORE INTO conflicts VALUES (?,?,?,?)",(e["tenant"],e["id"],old[0],e["payload_hash"]))
            return "CONFLICT"
        conn.execute("INSERT INTO events VALUES (?,?,?,?,?,?,?)",(e["tenant"],e["id"],e["payload_hash"],e["timestamp"],e["kind"],e["outcome"],e["asset"]))
        return "INSERTED"
def query(conn,tenant,start,end):
    if not tenant or start>=end: raise ValueError("scope")
    return conn.execute("SELECT id,kind,outcome,asset FROM events WHERE tenant=? AND t>=? AND t<? ORDER BY t,id",(tenant,start,end)).fetchall()
