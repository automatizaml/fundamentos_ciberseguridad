"""Replay transaccional lógico de aula con secuencia contigua y scope."""
def init(conn):
    conn.executescript("CREATE TABLE IF NOT EXISTS state(tenant TEXT,id TEXT,value TEXT,PRIMARY KEY(tenant,id)); CREATE TABLE IF NOT EXISTS checkpoint(tenant TEXT PRIMARY KEY,seq INTEGER NOT NULL);")
def apply(conn,tenant,events,target):
    if not tenant or target<0: raise ValueError("scope")
    with conn:
        row=conn.execute("SELECT seq FROM checkpoint WHERE tenant=?",(tenant,)).fetchone()
        seq=row[0] if row else 0
        if target<seq: raise ValueError("rollback not allowed")
        for e in events:
            if e["tenant"]!=tenant: raise ValueError("scope")
            n=e["seq"]
            if type(n) is not int or n!=seq+1: raise ValueError("sequence")
            if n>target: break
            conn.execute("INSERT INTO state VALUES(?,?,?) ON CONFLICT(tenant,id) DO UPDATE SET value=excluded.value",(tenant,e["id"],e["value"]))
            seq=n
        if seq!=target: raise ValueError("incomplete")
        conn.execute("INSERT INTO checkpoint VALUES(?,?) ON CONFLICT(tenant) DO UPDATE SET seq=excluded.seq",(tenant,seq))
    return seq
