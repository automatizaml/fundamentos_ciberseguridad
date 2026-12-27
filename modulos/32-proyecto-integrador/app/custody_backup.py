"""Snapshot SQLite + todos los objetos referenciados, manifiesto sellado y restore aislado.
La custodia del ancla, keyring y ledger posterior es EXTERNA al bundle.
No promociona una copia ni modifica el origen o S3.
"""
from contextlib import closing
import hmac
import os
import secrets
import sqlite3
import tempfile
from pathlib import Path
from .archive_tiers import require,integer,hexstr,strict_json,read_at,write_at,MAX_BLOB,row_check,validate_keys
from .backup import LIMIT,audit_check,ledger_parse,quarantine_sqlite
from .crypto import canonical,seal,unseal,sha,validate_keyring
from .custody_binding import binding,enforce
from .db import Database
from .history import checked,scrub
from .history_schema import present,TENANTS,FIELDS
from .history_store import Store
from .log_reader import private_dir
from .migrations import assert_schema
from .service import Service

MAX_OBJECTS=2048
MAX_TOTAL=128*1024*1024
MAX_MANIFEST=1024*1024
MANIFEST_AAD="lab32/custody-backup/v1/manifest"
def db_aad(bid):return "lab32/custody-backup/v1/"+bid+"/database"
def keys_ok(keys,key):
    validate_keyring(keys);validate_keys(keys["audit"],key)
    require(key not in [*keys["data"].values(),keys["backup"],keys["ledger"],keys["limiter"]],"HISTORY_KEY_REUSE")
def snapshot_file(source,dest):
    """Online backup API: un estado de DB consistente, no copia cruda del WAL."""
    with closing(sqlite3.connect(Path(source).resolve().as_uri()+"?mode=ro",uri=True)) as src,closing(sqlite3.connect(dest)) as dst:
        src.backup(dst)
        require(dst.execute("PRAGMA integrity_check").fetchone()[0]=="ok","SNAPSHOT_INTEGRITY")
    require(0<dest.stat().st_size<=LIMIT,"SNAPSHOT_BOUND")

class BundleStore(Store):
    """Lectura OFFLINE exclusivamente; identidad del snapshot no equivale a S3 activo."""
    def __init__(self,path,identity):super().__init__(path);self.binding=identity
    def put_once(self,*args):raise ValueError("RECOVERY_READ_ONLY")

def inventory(db,keys,key,store):
    s=Service(db,keys)
    with db.tx() as c:
        assert_schema(c);s.ready(c)
        require(present(c),"HISTORY_EXTENSION")
        enforce(c,store);identity=binding(c)
        require(c.one("PRAGMA integrity_check")[0]=="ok" and not c.all("PRAGMA foreign_key_check"),"SNAPSHOT_INTEGRITY")
        require(c.one("SELECT 1 FROM history_policy LIMIT 1") is not None,"HISTORY_INACTIVE")
        objs=[];hot=0
        for t in TENANTS:
            c.tenant(t)
            for r in c.all("SELECT * FROM siem_events WHERE tenant=? ORDER BY event_no",(t,)):
                row_check(s,t,{k:r[k] for k in FIELDS});hot+=1
            for row in c.all("SELECT * FROM history_batch WHERE tenant=? AND state='committed' ORDER BY batch_id",(t,)):
                b=checked(s,t,row)
                require(hexstr(b["cipher_sha"],64) and integer(b["cipher_bytes"],35,MAX_BLOB),"OBJECT_DESCRIPTOR")
                objs.append({"tenant":t,"batch":b["batch_id"],"sha256":b["cipher_sha"],"bytes":b["cipher_bytes"],"rows":b["row_count"]})
            dup=c.one("""SELECT count(*) n FROM (
                SELECT event_no FROM siem_events WHERE tenant=?
                UNION ALL SELECT event_no FROM history_outbox WHERE tenant=?
                UNION ALL SELECT event_no FROM history_index WHERE tenant=?
                ) x GROUP BY event_no HAVING count(*)>1 LIMIT 1""",(t,t,t))
            require(dup is None,"TIER_DUPLICATE")
        require(len(objs)<=MAX_OBJECTS and sum(x["bytes"] for x in objs)<=MAX_TOTAL,"BUNDLE_BOUND")
    return identity,objs,hot

def verification(db,keys,key,store):
    # DB es snapshot privado, no hay mutaciones entre inventario y scrub.
    identity,objs,hot=inventory(db,keys,key,store)
    s=Service(db,keys)
    counts={t:scrub(s,t,store,key) for t in TENANTS}
    return {"binding":identity,"objects":objs,"hot":hot,"counts":counts,"audit":audit_check(db,keys)}

def create_bundle(db,keys,key,store,dest):
    require(db.path is not None,"SQLITE_ONLY");keys_ok(keys,key)
    dest=Path(dest);bid=secrets.token_hex(16)
    # A new directory is never treated as a complete bundle until manifest.enc is durable.
    with tempfile.TemporaryDirectory(prefix="custody-snapshot-") as work:
        snap=Path(work)/"snapshot.db";snapshot_file(db.path,snap)
        sd=Database(sqlite_path=snap)
        identity,objects,_=inventory(sd,keys,key,store)
        source=store.strict_view() if hasattr(store,"strict_view") else store
        dest.mkdir(mode=0o700,exist_ok=False);(dest/"objects").mkdir(mode=0o700)
        copy=BundleStore(dest/"objects",identity)
        with private_dir(dest/"objects") as out:
            for obj in objects:
                t,b=obj["tenant"],obj["batch"];blob=source.get(t,b)
                require(len(blob)==obj["bytes"] and sha(blob)==obj["sha256"],"OBJECT_ANCHOR")
                write_at(out,copy.name(t,b),blob)
            os.fsync(out)
        # Verify every copied object, batch, locator and pending row before publish.
        observed=verification(sd,keys,key,copy)
        require(observed["objects"]==objects,"SNAPSHOT_INVENTORY")
        ciphertext=seal(keys["backup"],db_aad(bid),snap.read_bytes())
        manifest={"version":1,"id":bid,"database":{"bytes":len(ciphertext),"sha256":sha(ciphertext)},**observed}
        encrypted=seal(keys["backup"],MANIFEST_AAD,canonical(manifest))
        require(len(encrypted)<=MAX_MANIFEST,"MANIFEST_BOUND")
        with private_dir(dest) as fd:
            write_at(fd,"database.enc",ciphertext)
            os.fsync(fd)
            write_at(fd,"manifest.enc",encrypted)
            os.fsync(fd)
        return {"anchor":sha(encrypted),"objects":len(objects),"hot":observed["hot"],"counts":observed["counts"],"binding":identity}

def restore_bundle(bundle,dest,anchor,ledger,keys,key):
    """Verificar desde copia independiente; publicar candidato RESTORE_PENDING, sin claves."""
    keys_ok(keys,key);require(hexstr(anchor,64),"EXTERNAL_ANCHOR")
    bundle,dest=Path(bundle),Path(dest)
    # The destination must not exist and its parent must be private.
    with private_dir(dest.parent):
        require(not os.path.lexists(dest),"DEST_EXISTS")
    with private_dir(bundle) as fd:
        require(set(os.listdir(fd))=={"objects","database.enc","manifest.enc"},"BUNDLE_FILES")
        encrypted=read_at(fd,"manifest.enc",MAX_MANIFEST)
        require(hmac.compare_digest(sha(encrypted),anchor),"MANIFEST_ANCHOR")
        m=strict_json(unseal(keys["backup"],MANIFEST_AAD,encrypted))
        require(isinstance(m,dict) and set(m)=={"version","id","database","binding","objects","hot","counts","audit"} and m["version"]==1 and hexstr(m["id"],32),"MANIFEST_FIELDS")
        cipher=read_at(fd,"database.enc",LIMIT+64)
        require(m["database"]=={"bytes":len(cipher),"sha256":sha(cipher)},"DATABASE_ANCHOR")
    plain=unseal(keys["backup"],db_aad(m["id"]),cipher)
    require(0<len(plain)<=LIMIT,"DATABASE_BOUND")
    rows=ledger_parse(ledger,keys)
    # Work in private disposable sibling; never publish a ready DB.
    with tempfile.TemporaryDirectory(dir=dest.parent,prefix=".restore-") as work:
        work=Path(work);candidate=work/"source.db";write_at_file(work,"source.db",plain)
        db=Database(sqlite_path=candidate)
        archived=BundleStore(bundle/"objects",m["binding"])
        observed=verification(db,keys,key,archived)
        require(all(observed[k]==m[k] for k in observed),"MANIFEST_INVENTORY")
        with private_dir(bundle/"objects") as fd:
            expected={archived.name(x["tenant"],x["batch"]) for x in observed["objects"]}
            require(set(os.listdir(fd))==expected,"OBJECT_FILES")
        # Preserve ciphertext objects in independent destination BEFORE exposing DB.
        candidate_dir=work/"candidate";candidate_dir.mkdir(mode=0o700);(candidate_dir/"objects").mkdir(mode=0o700)
        with private_dir(candidate_dir/"objects") as fd:
            for obj in observed["objects"]:
                t,b=obj["tenant"],obj["batch"];blob=archived.get(t,b)
                require(len(blob)==obj["bytes"] and sha(blob)==obj["sha256"],"OBJECT_ANCHOR")
                write_at(fd,archived.name(t,b),blob)
            os.fsync(fd)
        quarantine_sqlite(db,rows);anchors=audit_check(db,keys)
        require(anchors==observed["audit"],"RESTORE_AUDIT")
        final=work/"final.db";snapshot_file(candidate,final)
        with closing(sqlite3.connect(final)) as check:
            require(check.execute("SELECT status FROM system_state WHERE id=1").fetchone()[0]=="RESTORE_PENDING","RESTORE_GATE")
            require(check.execute("SELECT count(*) FROM sessions WHERE revoked=0").fetchone()[0]==0,"RESTORE_SESSIONS")
        with private_dir(candidate_dir) as fd:
            write_at(fd,"lab.db",final.read_bytes());write_at(fd,"recovery.json",canonical({"state":"RESTORE_PENDING","anchor":anchor,"binding":m["binding"]}))
            os.fsync(fd)
        # mkdir exclusive at final path. Only quarantined material copied; absence of recovery marker means incomplete.
        dest.mkdir(mode=0o700,exist_ok=False);(dest/"objects").mkdir(mode=0o700)
        with private_dir(dest/"objects") as fd:
            for obj in observed["objects"]:
                name=archived.name(obj["tenant"],obj["batch"])
                with private_dir(candidate_dir/"objects") as src:blob=read_at(src,name,MAX_BLOB)
                require(sha(blob)==obj["sha256"],"RESTORE_OBJECT")
                write_at(fd,name,blob)
            os.fsync(fd)
        with private_dir(dest) as fd:
            write_at(fd,"lab.db",final.read_bytes());write_at(fd,"recovery.json",canonical({"state":"RESTORE_PENDING","anchor":anchor,"binding":m["binding"]}))
            os.fsync(fd)
        return {"state":"RESTORE_PENDING","objects":len(observed["objects"]),"hot":observed["hot"],"counts":observed["counts"],"ledger_rows":len(rows),"audit":anchors}

def write_at_file(root,name,data):
    with private_dir(root) as fd:write_at(fd,name,data)
