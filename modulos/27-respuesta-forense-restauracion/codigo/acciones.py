"""Ledger CAS real de una propuesta, sin side effects externos."""
def init(conn):
    conn.execute("CREATE TABLE actions (id TEXT PRIMARY KEY,tenant TEXT NOT NULL,state TEXT NOT NULL,version INTEGER NOT NULL)")
    conn.execute("INSERT INTO actions VALUES ('a1','a','PROPOSED',0)");conn.commit()
def advance(conn,id,tenant,expected,from_state,to_state):
    if (from_state,to_state) not in {("PROPOSED","APPROVED"),("APPROVED","DRY_RUN_REVIEW"),("DRY_RUN_REVIEW","CLOSED")}:
        return "INVALID"
    with conn:
        cur=conn.execute("UPDATE actions SET state=?,version=version+1 WHERE id=? AND tenant=? AND version=? AND state=?",(to_state,id,tenant,expected,from_state))
        return "UPDATED" if cur.rowcount==1 else "STALE_OR_SCOPE"
