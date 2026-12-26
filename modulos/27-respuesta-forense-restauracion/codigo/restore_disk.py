"""Ejercicio SQLite WAL sobre archivos NUEVOS dentro de temporal propio."""
import sqlite3
from contextlib import closing
from pathlib import Path
from huella import sha
def run(root):
    root=Path(root); src=root/"origin.sqlite"; dst=root/"restore.sqlite"
    # x crea exclusivamente dentro de temporal controlado, no sobreescribe.
    for p in (src,dst):
        with p.open("xb"): pass
    with closing(sqlite3.connect(src)) as a,closing(sqlite3.connect(dst)) as b:
        mode=a.execute("PRAGMA journal_mode=WAL").fetchone()[0]
        a.execute("CREATE TABLE ledger(id INTEGER PRIMARY KEY, value TEXT)")
        a.executemany("INSERT INTO ledger VALUES (?,?)",[(1,"a"),(2,"b")]);a.commit()
        a.backup(b)
        a.execute("INSERT INTO ledger VALUES (3,'later')");a.commit()
        origin=a.execute("SELECT COUNT(*) FROM ledger").fetchone()[0]
        restored=b.execute("SELECT COUNT(*) FROM ledger").fetchone()[0]
        integrity=b.execute("PRAGMA integrity_check").fetchone()[0]
    return {"mode":mode,"origin":origin,"restore":restored,"integrity":integrity,"sha256":sha(dst.read_bytes())}
