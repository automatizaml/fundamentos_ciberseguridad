"""Dos conexiones SQLite reales a una base propia efímera, sin paralelismo no controlado."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sqlite3
def ejecutar():
    with TemporaryDirectory(prefix="curso18-") as d:
        p=Path(d)/"version.sqlite"
        a=sqlite3.connect(p,isolation_level=None,timeout=0)
        try:
            a.execute("CREATE TABLE t(id INTEGER PRIMARY KEY,version INTEGER NOT NULL)")
            a.execute("INSERT INTO t VALUES(1,1)")
            b=sqlite3.connect(p,isolation_level=None,timeout=0)
            try:
                va=a.execute("SELECT version FROM t").fetchone()[0]
                vb=b.execute("SELECT version FROM t").fetchone()[0]
                x=a.execute("UPDATE t SET version=version+1 WHERE id=? AND version=?",(1,va)).rowcount
                y=b.execute("UPDATE t SET version=version+1 WHERE id=? AND version=?",(1,vb)).rowcount
                return {"lecturas":[va,vb],"actualizaciones":[x,y],"final":b.execute("SELECT version FROM t").fetchone()[0]}
            finally:b.close()
        finally:a.close()
def ejemplo():return ejecutar()
if __name__=="__main__":print(ejemplo())
