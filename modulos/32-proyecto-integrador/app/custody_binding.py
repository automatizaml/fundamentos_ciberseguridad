"""Identidad de almacenamiento persistente, sólo instalación offline antes de activar política."""
import re
from .archive_tiers import require
from .history_schema import present

def valid(x):return isinstance(x,str) and re.fullmatch(r"dual-s3:[a-f0-9]{32}",x) is not None
def binding(c):
    if c.pg:found=c.one("SELECT to_regclass('lab32.history_custody') IS NOT NULL AS present")["present"]
    else:found=c.one("SELECT 1 AS n FROM sqlite_master WHERE type='table' AND name='history_custody'") is not None
    if not found:return "local"
    rows=c.all("SELECT id,binding FROM history_custody")
    require(len(rows)==1 and rows[0]["id"]==1 and valid(rows[0]["binding"]),"CUSTODY_BINDING")
    return rows[0]["binding"]
def matches(c,store):
    return store is not None and binding(c)==getattr(store,"binding","local")
def enforce(c,store):require(matches(c,store),"CUSTODY_BINDING_MISMATCH")
def bind_sqlite(db,identity):
    require(db.path is not None and valid(identity),"CUSTODY_BINDING")
    with db.tx(True) as c:
        require(present(c) and c.one("SELECT status FROM system_state WHERE id=1")["status"]=="LAB_READY","CUSTODY_SCHEMA")
        require(binding(c)=="local" and c.one("SELECT 1 FROM history_policy LIMIT 1") is None,"CUSTODY_FRESH_ONLY")
        c.execute("CREATE TABLE history_custody(id INTEGER PRIMARY KEY CHECK(id=1),binding TEXT NOT NULL)")
        c.execute("INSERT INTO history_custody VALUES(1,?)",(identity,))
        require(binding(c)==identity,"CUSTODY_BINDING")
