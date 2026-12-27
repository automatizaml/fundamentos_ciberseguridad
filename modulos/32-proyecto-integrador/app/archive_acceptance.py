"""Integra el SIEM real de aula, snapshot hot y copias históricas de prueba."""
import argparse
import json
import secrets
import tempfile
from pathlib import Path
from .archive_tiers import Archive,ArchiveError,snapshot_hot,require
from .crypto import validate_keyring
from .db import Database
from .performance import run,pg_fixture,TENANTS
from .service import Service
from .cli import setup,credentials_path
from .agent_client import private_read

def exact(service,t):
    with service.db.tx() as c:
        c.tenant(t)
        if c.pg:require(c.one("SELECT count(*) n FROM siem_events WHERE tenant<>?",(t,))["n"]==0,"RLS")
        return [dict(r) for r in c.all("SELECT * FROM siem_events WHERE tenant=? ORDER BY event_no",(t,))]

def prove(service,root,expected):
    key=secrets.token_hex(32);n=0;copies=0;cross=0
    for t in TENANTS:
        before=exact(service,t);require(len(before)==expected,"HOT_COUNT")
        anchor=snapshot_hot(service,t,root/(t+"-warm"),key)
        a=Archive(root/(t+"-warm"),anchor,t,service.keys["audit"],key)
        require(a.verify()["verified_rows"]==expected,"WARM_COUNT")
        require(a.search(before[0]["event_no"],before[-1]["event_no"])["events"]==before,"WARM_EXACT")
        other=next(x for x in TENANTS if x!=t)
        try:Archive(root/(t+"-warm"),anchor,other,service.keys["audit"],key)
        except ArchiveError:cross+=1
        else:raise ArchiveError("CROSS_TENANT")
        cold=root/(t+"-cold");copies+=a.cold_copy(cold)["verified_rows"]
        require(Archive(cold,anchor,t,service.keys["audit"],key).search(before[0]["event_no"],before[-1]["event_no"])["events"]==before,"COLD_EXACT")
        require(before==exact(service,t),"HOT_UNCHANGED");n+=len(before)
    return {"scope":"actual_fixture_hot_to_encrypted_warm_cold","backend":"pg" if service.db.dsn else "sqlite",
            "rows_exact":n,"cold_verified_rows":copies,"cross_tenant_rejected":cross,
            "original_hot_unchanged":True,"sql_rls_checked":service.db.dsn is not None,
            "keys_ephemeral":True,"automatic_purge":False}

def sqlite_fixture():
    with tempfile.TemporaryDirectory(prefix="lab32-archive-e2e-") as parent:
        root=Path(parent)/"instance";setup(root)
        db=Database(sqlite_path=root/"lab.db")
        keys=validate_keyring(json.loads(private_read(root/"keys.json",32768)))
        creds=json.loads(private_read(credentials_path(root),32768))
        run(db,db,keys,creds,"smoke","sqlite")
        return prove(Service(db,keys),Path(parent),24)

def postgres_fixture(root):
    from .pg_siem_worker import read_dsn
    from .db_pool import PooledDatabase
    pg_fixture(root,"smoke","pool")
    keys=validate_keyring(json.loads(private_read(root/"instance/keys.json",32768)))
    with PooledDatabase(read_dsn(root/"api-host.dsn","lab32_runtime"),2) as db:
        # Archive key only lives within the experiment; no inaccessible artifact retained.
        with tempfile.TemporaryDirectory(prefix="archive-acceptance-",dir=root) as work:
            return prove(Service(db,keys),Path(work),24)

def main():
    import os,sys
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--authorized-disposable-linux-vm",action="store_true");a=p.parse_args()
    if not a.authorized_disposable_linux_vm or not sys.platform.startswith("linux") or os.getuid()==0:
        p.error("requires authorized disposable Linux nonroot fixture")
    try:print(json.dumps(sqlite_fixture(),sort_keys=True));return 0
    except Exception as exc:print("HOLD_ARCHIVE_ACCEPTANCE: "+type(exc).__name__);return 1
if __name__=="__main__":raise SystemExit(main())
