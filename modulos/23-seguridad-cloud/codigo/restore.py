"""Backup y restore real SQLite propio en memoria + manifiesto documental."""
import sqlite3,tempfile,hashlib
from pathlib import Path
DOC=b"fixture documental"
def h(b):return hashlib.sha256(b).hexdigest()
def demo():
    with tempfile.TemporaryDirectory() as name:
        p=Path(name);src=sqlite3.connect(":memory:");snap=sqlite3.connect(p/"backup.db");rest=sqlite3.connect(":memory:")
        try:
            src.execute("CREATE TABLE docs(id INTEGER PRIMARY KEY, tenant TEXT, sha TEXT)");src.execute("INSERT INTO docs VALUES(1,'a',?)",(h(DOC),));src.commit()
            src.backup(snap);(p/"doc.txt").write_bytes(DOC)
            src.execute("UPDATE docs SET sha=?",(h(b"v2"),));src.commit()
            snap.backup(rest);row=rest.execute("SELECT tenant,sha FROM docs WHERE id=1").fetchone()
            return {"integridad":rest.execute("PRAGMA integrity_check").fetchone()[0]=="ok","coherente":row==("a",h((p/"doc.txt").read_bytes())),"distinto_origen":row[1]!=src.execute("SELECT sha FROM docs").fetchone()[0],"documento_alterado":row[1]==h(b"alterado")}
        finally:src.close();snap.close();rest.close()
if __name__=="__main__":print(demo())
