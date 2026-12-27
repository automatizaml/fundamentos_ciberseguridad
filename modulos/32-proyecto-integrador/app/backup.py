"""SQLite local: snapshot cifrado, ledger autenticado, restore en cuarentena."""
import hmac
import json
import os
import sqlite3
import tempfile
from pathlib import Path
from .crypto import canonical,mac,seal,unseal,sha,write_private
from .db import Database

LIMIT=16*1024*1024  # cota deliberada de aula

def audit_check(db,keys):
    """Devuelve anclas observadas. En PG revisar por tenant con rol separado; aquí SQLite."""
    if db.path is None: raise ValueError("solo SQLite")
    anchors={}
    with db.tx() as c:
        for t in c.all("SELECT id FROM tenants ORDER BY id"):
            tenant=t["id"]; prev="0"*64; n=0
            for r in c.all("SELECT * FROM audit WHERE tenant=? ORDER BY seq",(tenant,)):
                n+=1
                digest=mac(bytes.fromhex(keys["audit"]),[tenant,n,r["stamp"],r["actor"],r["event"],r["obj"],prev])
                if r["seq"]!=n or r["prev"]!=prev or not hmac.compare_digest(digest,r["hash"]):
                    raise ValueError("audit_invalid")
                prev=digest
            anchors[tenant]={"seq":n,"hash":prev}
    return anchors

def ledger_export(db,keys):
    if db.path is None: raise ValueError("solo SQLite")
    with db.tx() as c:
        rows=[dict(r) for r in c.all("SELECT tenant,doc,created FROM suppressions ORDER BY tenant,doc")]
    payload={"schema":1,"rows":rows}
    return canonical({"payload":payload,"mac":mac(bytes.fromhex(keys["ledger"]),payload)})

def ledger_parse(blob,keys):
    x=json.loads(blob)
    if not hmac.compare_digest(x["mac"],mac(bytes.fromhex(keys["ledger"]),x["payload"])): raise ValueError("ledger_invalid")
    if x["payload"]["schema"]!=1: raise ValueError("ledger_version")
    return x["payload"]["rows"]

def backup(db,keys,path):
    if db.path is None: raise ValueError("solo SQLite")
    # Snapshot transaction engine, not a raw copy of live WAL filesystem.
    from contextlib import closing
    with tempfile.TemporaryDirectory() as d:
        snap=Path(d)/"snap.db"
        with closing(sqlite3.connect(db.path.resolve().as_uri()+"?mode=ro",uri=True)) as src, closing(sqlite3.connect(snap)) as dst:
            src.backup(dst)
            # A DB-only backup cannot certify a history-enabled instance: objects and key are separate.
            if dst.execute("SELECT 1 FROM sqlite_master WHERE name='history_policy' AND type='table'").fetchone() and dst.execute("SELECT 1 FROM history_policy LIMIT 1").fetchone():
                raise ValueError("history_backup_requires_coordinated_snapshot")
            result=dst.execute("PRAGMA integrity_check").fetchone()[0]
            if result!="ok": raise ValueError("integrity_failed")
        if snap.stat().st_size>LIMIT: raise ValueError("backup_limit")
        snapshot=snap.read_bytes()
        b=seal(keys["backup"],"lab32/sqlite-backup/v1",snapshot)
        write_private(path,b)
        return {"bytes":len(b),"sha256":sha(b)}

def quarantine_sqlite(db,rows):
    """Revoke restored credentials and apply independent deletion ledger. No promotion."""
    with db.tx(True) as c:
        c.execute("UPDATE system_state SET status='RESTORE_PENDING' WHERE id=1")
        c.execute("UPDATE sessions SET revoked=1")
        # No reintroducir códigos de recuperación ni altas pendientes de un snapshot antiguo.
        tables={r["name"] for r in c.all("SELECT name FROM sqlite_master WHERE type='table'")}
        for table in ("mfa_pending","mfa_recovery"):
            if table in tables: c.execute("DELETE FROM "+table)
        # Una copia anterior no debe reactivar credenciales de agentes revocadas.
        if "agent_credentials" in tables: c.execute("DELETE FROM agent_credentials")
        if "assets" in tables: c.execute("UPDATE assets SET enabled=0,revision=revision+1")
        for table in ("siem_runtime","siem_collector_report"):
            if table in tables:c.execute("DELETE FROM "+table)
        if "siem_stream" in tables: c.execute("DELETE FROM siem_stream")
        if "siem_queue" in tables: c.execute("UPDATE siem_queue SET state='held',reason='restore_quarantine'")
        if "soc_incidents" in tables: c.execute("UPDATE soc_incidents SET signal='unknown',revision=revision+1 WHERE workflow<>'resolved'")
    with db.tx(True) as c:
        if c.one("PRAGMA integrity_check")[0]!="ok" or c.all("PRAGMA foreign_key_check"): raise ValueError("integrity_failed")
        for row in rows:
            existing=c.one("SELECT id FROM docs WHERE tenant=? AND id=?",(row["tenant"],row["doc"]))
            if existing:
                c.execute("UPDATE docs SET deleted=1 WHERE tenant=? AND id=?",(row["tenant"],row["doc"]))
                c.execute("INSERT INTO suppressions VALUES(?,?,?) ON CONFLICT(tenant,doc) DO NOTHING",
                          (row["tenant"],row["doc"],row["created"]))

def restore_candidate(archive,destination,ledger,keys):
    dest=Path(destination)
    if dest.exists(): raise FileExistsError("destino existente")
    src=Path(archive)
    if src.stat().st_size>LIMIT+64: raise ValueError("backup_limit")
    plaintext=unseal(keys["backup"],"lab32/sqlite-backup/v1",src.read_bytes())
    rows=ledger_parse(ledger,keys)
    # Never expose a LAB_READY candidate even on interruption: work in private temp
    # directory on same filesystem, checkpoint, then publish a fresh file only.
    with tempfile.TemporaryDirectory(dir=dest.parent) as work:
        candidate=Path(work)/"candidate.db"
        write_private(candidate,plaintext)
        db=Database(sqlite_path=candidate)
        with db.tx(True) as c:
            from .history_schema import present
            if present(c) and c.one("SELECT 1 FROM history_policy LIMIT 1"):
                raise ValueError("history_restore_requires_coordinated_snapshot")
        quarantine_sqlite(db,rows)
        anchors=audit_check(db,keys)
        # SQLite backup again to a single consistent file; verify its state.
        final=Path(work)/"final.db"
        from contextlib import closing
        with closing(sqlite3.connect(candidate)) as srcdb, closing(sqlite3.connect(final)) as dstdb:
            srcdb.backup(dstdb)
            assert dstdb.execute("SELECT status FROM system_state WHERE id=1").fetchone()[0]=="RESTORE_PENDING"
        if final.stat().st_size>LIMIT: raise ValueError("restore_limit")
        write_private(dest,final.read_bytes())
    return {"state":"RESTORE_PENDING","anchors":anchors,"ledger_rows":len(rows),"sessions_revoked":True}
