"""Extensión de aceptación nativa de custodia: claves mixtas, recibos y DR.
Sólo se invoca desde custody_native, con fixture S3 y VM propia ya verificados.
"""
import time
from datetime import datetime,timezone
from .archive_tiers import require,ArchiveError
from .assets import Assets
from .backup import ledger_export
from .crypto import sha
from .custody import object_key
from .custody_backup import create_bundle,restore_bundle
from .history import History,drain,scrub
from .history_keys import advance_sqlite,append_key,generation,validate
from .history_schema import TENANTS
from .history_store import load_storage
from .pg_siem_worker import WorkerService
from .resilience import report,parse,compare
from .service import Service
from .siem import Siem,tick_tenant
from .siem_model import scenario
from .staging import SQL

def add_batch(db,wdb,keys,creds,reader,writer,key,label,clock):
    """Three new real synthetic events per tenant; logical clock only for fixture retention."""
    svc=Service(db,keys,clock=lambda:clock[0]);w=svc if db.path else WorkerService(wdb,keys["audit"],clock=lambda:clock[0])
    agents={}
    for t in TENANTS:
        u=next(x for x in creds if x["login"]==t+"-manager")
        tok=svc.login(u["login"],u["password"])["access_token"]
        agents[t]=Assets(svc).create(tok,label)["agent_token"]
        Siem(svc).ingest(agents[t],scenario(1,clock[0],"normal"))
    clock[0]+=901
    for t in TENANTS:
        with wdb.tx(True) as c:
            w.ready(c);c.tenant(t,True);r=tick_tenant(w,c,t);require(r["events"]==3 and r["pruned"]==3,"ROTATION_CAPTURE")
        require(drain(w,t,writer,key)["rows"]==3,"ROTATION_DRAIN")
    return svc

def rotation(f,root,db,wdb,keys,creds,reader,key,stage=None,pitr=None):
    s=Service(db,keys);old={}
    for t in TENANTS:
        raw,anchor=report(s,t,reader,key);old[t]=parse(raw,anchor,keys["audit"])
        require(old[t]["key_generations"]=={"0":1},"LEGACY_VERSION")
    print("RESILIENCE_LEGACY_RECEIPTS",flush=True)
    forbidden=[keys["audit"],*keys["data"].values(),keys["backup"],keys["ledger"],keys["limiter"]]
    if stage:
        new=append_key(root,key,forbidden);validate(keys["audit"],new,forbidden[1:])
        stage.sql("postgres","lab32",("\\set crypto_anchor "+new.anchor+"\n").encode()+(SQL/"23-history-crypto.sql").read_bytes())
        require(stage.sql("postgres","lab32",b"SELECT NOT has_table_privilege('lab32_runtime','lab32.history_crypto','UPDATE') AND NOT has_table_privilege('lab32_worker_runtime','lab32.history_crypto','UPDATE');").strip()==b"t","CRYPTO_PG_ROLE")
    else:new=advance_sqlite(db,root,keys["audit"],forbidden[1:],0)
    reader,new=load_storage(root);writer,_=load_storage(root,write=True)
    clock=[int(time.time())]
    svc=add_batch(db,wdb,keys,creds,reader,writer,new,"resilience-generation-1",clock)
    for t in TENANTS:
        u=next(x for x in creds if x["login"]==t+"-manager")
        tok=svc.login(u["login"],u["password"])["access_token"]
        require(not History(svc,reader,key).status(tok)["available"],"STALE_KEY_ACCEPTED")
        h=History(svc,reader,new)
        require(len(h.search(tok,limit=50)["events"])==27,"MIXED_ROWS")
        require(scrub(svc,t,reader,new)["verified_archived"]==27,"MIXED_SCRUB")
        raw,anchor=report(svc,t,reader,new);observed=parse(raw,anchor,keys["audit"])
        require(observed["key_generations"]=={"0":1,"1":1},"MIXED_GENERATIONS")
        require(compare(old[t],observed)["new_batches"]==1,"RECEIPT_CONTINUITY")
        health=h.resilience(tok);require(health["state"]=="OBSERVED" and health["scanned"]==2,"HEALTH_UI")
    print("RESILIENCE_MIXED_KEYS",flush=True)
    result={"mixed_rows":54,"legacy_versions_preserved":True,"stale_key_rejected":True,"generation":1,"receipt_continuity":True}
    if not stage:
        dest=root.parent/"mixed-bundle";candidate=root.parent/"mixed-candidate"
        start=time.monotonic();b=create_bundle(db,keys,new,reader,dest);captured=time.monotonic()
        ledger=ledger_export(db,keys);f.stop(0);f.stop(1);restore_start=time.monotonic()
        try:r=restore_bundle(dest,candidate,b["anchor"],ledger,keys,new)
        finally:
            elapsed=time.monotonic()-restore_start;f.start(0);f.start(1)
        require(r["state"]=="RESTORE_PENDING" and sum(v["verified_archived"] for v in r["counts"].values())==54,"MIXED_RESTORE")
        result.update(mixed_restore_rows=54,backup_seconds=round(captured-start,6),restore_validation_seconds=round(elapsed,6))
    return result,reader,new,clock

def drift(f,db,keys,reader,key):
    """Ejecutar la misma prueba en el fixture SQLite o PG ya aislado."""
    from tempfile import TemporaryDirectory
    from pathlib import Path
    from .custody_sweep import step

    context = (Service(db, keys), reader, key)
    with TemporaryDirectory() as directory:
        progress = Path(directory)
        for tenant in TENANTS:
            page = step(context, tenant, progress, action="init", size=1)
            require(page["state"] == "PARTIAL", "SWEEP_NATIVE_FIRST")
            while page["remaining"]:
                previous = page["remaining"]
                page = step(context, tenant, progress, size=1)
                require(page["remaining"] < previous, "SWEEP_NATIVE_PROGRESS")
            require(page["state"] == "COMPLETE", "SWEEP_NATIVE_COMPLETE")
        result = _drift(f, db, keys, reader, key)
        changed = step(context, "lab-a", progress, size=32)
        require(changed["state"] == "HOLD" and changed["failed"] == 1, "SWEEP_NATIVE_DRIFT")
        require(step(context, "lab-b", progress, size=32)["state"] == "COMPLETE",
                "SWEEP_NATIVE_ISOLATION")
        return {**result, "sweep_resume_and_drift": True}


def _drift(f,db,keys,reader,key):
    """Same bytes, same logical name, new version: first anchor must detect drift."""
    svc=Service(db,keys);t="lab-a"
    raw,anchor=report(svc,t,reader,key);before=parse(raw,anchor,keys["audit"])
    entry=before["records"][0];bid=entry["batch"];version=entry["replicas"]["a"]["version_id"]
    store=reader.primary;blob=store.get(t,bid)
    # Admin-only intentional shadow on synthetic fixture, no application permission escalation.
    import hashlib,base64
    f.admin[0].put_object(Bucket=store.bucket,Key=object_key(t,bid),Body=blob,
                          ContentMD5=base64.b64encode(hashlib.md5(blob,usedforsecurity=False).digest()).decode())
    pinned,receipt=store.observe(t,bid,version)
    require(pinned==blob and receipt["version_id"]==version,"PINNED_VERSION")
    raw,anchor=report(svc,t,reader,key);after=parse(raw,anchor,keys["audit"])
    try:compare(before,after)
    except ArchiveError as exc:require(str(exc)=="RECEIPT_VERSION_DRIFT","DRIFT_REASON")
    else:raise ArchiveError("DRIFT_NOT_DETECTED")
    return {"same_cipher_new_version_detected":True,"pinned_version_retrieved":True}
