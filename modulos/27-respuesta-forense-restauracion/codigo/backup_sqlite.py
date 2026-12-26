"""Backup SQLite real de una base ficticia propia a destino separado."""
import sqlite3
def init(conn):
    conn.execute("CREATE TABLE documents (tenant TEXT NOT NULL, id TEXT NOT NULL, status TEXT NOT NULL, PRIMARY KEY(tenant,id))")
    conn.executemany("INSERT INTO documents VALUES(?,?,?)",[("a","d1","signed"),("a","d2","pending"),("b","d1","pending")]);conn.commit()
def backup(source,dest):
    if source is dest: raise ValueError("separate connection")
    source.backup(dest)
    return dest.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
def verify(conn,expected):
    actual=conn.execute("SELECT tenant,id,status FROM documents ORDER BY tenant,id").fetchall()
    return {"integrity":conn.execute("PRAGMA integrity_check").fetchone()[0],"same":actual==sorted(expected),"rows":len(actual)}
