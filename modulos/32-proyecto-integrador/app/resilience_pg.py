"""Physical PITR plus frozen S3 inventory. Only the owned, disposable PG17 stage.
Candidate has private Unix socket, no TCP, recovery paused. Never promotes.
WAL/base backup remain private inside the ephemeral container (not production encryption).
"""
import json
import os
import re
import time
from pathlib import Path
from .archive_tiers import require,ArchiveError,strict_json,MAX_BLOB,write_at,read_at
from .crypto import canonical,sha,seal,unseal
from .history import checked,decoded,LOC
from .history_schema import TENANTS
from .history_store import Store,load_storage
from .log_reader import private_dir
from .resilience import report,parse
from .service import Service
from .resilience_native import add_batch

P="/tmp/lab32-coordinated-pitr"
TARGET="lab32_custody_good"
TABLES={"history_policy":"tenant","history_batch":"tenant,batch_id","history_outbox":"tenant,event_no",
        "history_index":"tenant,event_no","history_custody":"id","history_crypto":"id",
        "siem_events":"tenant,event_no","siem_stats":"tenant","audit":"tenant,seq"}

def sh(stage,script,timeout=120):
    return stage.run("exec","-T","--user","postgres","db","bash","-s",data=("set -Eeuo pipefail\numask 077\n"+script).encode(),timeout=timeout)
def sql(stage,body,candidate=False):
    if not candidate:return stage.sql("postgres","lab32",body.encode())
    return stage.run("exec","-T","--user","postgres","db","psql","-X","-qAt","-h",P+"/socket","-p","55500",
        "-U","postgres","-d","lab32","-v","ON_ERROR_STOP=1",data=body.encode(),timeout=30)
def state(stage,candidate=False):
    return {tab:json.loads(sql(stage,"SELECT COALESCE(jsonb_agg(to_jsonb(x) ORDER BY "+order+"),'[]'::jsonb) FROM lab32."+tab+" x;",candidate))
            for tab,order in TABLES.items()}

def prepare(stage):
    require(stage.sql("postgres","lab32",b"SHOW server_version_num;").strip().startswith(b"17"),"PITR_PG17")
    sh(stage,f'mkdir -m 700 {P}; mkdir -m 700 {P}/wal {P}/sealed {P}/socket')
    # Stage DB belongs to this fixture; no external endpoint or global host config.
    sql(stage,"ALTER SYSTEM SET archive_mode='on';\nALTER SYSTEM SET archive_command = $$test -f "+P+
        "/wal/%f && cmp -s %p "+P+"/wal/%f || (test ! -e "+P+"/wal/%f && cp %p "+P+"/wal/%f.tmp && sync -f "+P+
        "/wal/%f.tmp && mv "+P+"/wal/%f.tmp "+P+"/wal/%f && sync -f "+P+"/wal)$$;")
    stage.run("restart","db",timeout=120)
    for _ in range(50):
        try:
            if sql(stage,"SHOW archive_mode;").strip()==b"on":break
        except Exception:pass
        time.sleep(.5)
    else:raise ValueError("PITR_ARCHIVER_READY")
    base=sh(stage,f'pg_basebackup -U postgres -D {P}/candidate -X stream -c fast --manifest-checksums=SHA256 >/dev/null\n'
                  f'pg_verifybackup {P}/candidate >/dev/null\nsha256sum {P}/candidate/backup_manifest | cut -d" " -f1',180).decode().strip()
    require(re.fullmatch("[a-f0-9]{64}",base) is not None,"PITR_BASE_MANIFEST")
    print("PITR_BASE_VERIFIED",flush=True)
    return base

def archive_target(stage,segment):
    require(re.fullmatch("[0-9A-F]{24}",segment) is not None,"PITR_SEGMENT_NAME")
    # Only copy fully archived segments, never active pg_wal. New later archive writes
    # remain in wal/, not in candidate's sealed input.
    raw=sh(stage,f'''
for _ in $(seq 1 45); do [[ -s {P}/wal/{segment} ]] && break; sleep 1; done
[[ -s {P}/wal/{segment} ]]
count=0
for f in {P}/wal/*; do
  name="$(basename "$f")"
  [[ "$name" =~ ^[0-9A-F]{{24}}$ ]] || continue
  count=$((count+1)); [[ "$count" -le 32 ]]
  cp "$f" "{P}/sealed/$name"
done
cd {P}/sealed
sha256sum * | sort -k2
''',75).decode()
    return hashes(raw,segment)

def hashes(raw,segment):
    result={}
    for line in raw.splitlines():
        h,name=line.split()
        require(re.fullmatch("[a-f0-9]{64}",h) and re.fullmatch("[0-9A-F]{24}",name) and name not in result,"PITR_WAL_HASH")
        result[name]=h
    require(segment in result and 1<=len(result)<=32,"PITR_WAL_INVENTORY")
    return result

def recovery(f,stage,root,db,wdb,keys,creds,reader,key,clock,base):
    """Base backup precedes rotation. Named target includes rotated archives; later batch excluded."""
    started=time.monotonic()
    before=state(stage);require(len(before["history_index"])==54 and not before["history_outbox"],"PITR_TARGET_ROWS")
    svc=Service(db,keys);dest=root/"pitr-objects";dest.mkdir(mode=0o700);store=Store(dest)
    objects=[];receipts={}
    with private_dir(dest) as fd:
        for t in TENANTS:
            raw,anchor=report(svc,t,reader,key);receipts[t]=anchor
            p=parse(raw,anchor,keys["audit"]);require(p["complete"],"PITR_RECEIPTS")
            write_at(fd,t+".receipt.json",raw)
            for r in p["records"]:
                blob=reader.strict_view().get(t,r["batch"])
                require(sha(blob)==r["sha256"],"PITR_OBJECT_SHA")
                write_at(fd,store.name(t,r["batch"]),blob)
                objects.append({"tenant":t,"batch":r["batch"],"sha256":sha(blob),"bytes":len(blob)})
        os.fsync(fd)
    lsn=sql(stage,"SELECT pg_create_restore_point('"+TARGET+"');").decode().strip()
    require(re.fullmatch("[0-9A-F]+/[0-9A-F]+",lsn) is not None,"PITR_LSN")
    segment=sql(stage,"SELECT pg_walfile_name('"+lsn+"'::pg_lsn);").decode().strip()
    # Explicit, real application commits after target; archived objects must not be
    # selected by restored SQL. Separate source remains readable, never rolled back.
    writer,_=load_storage(root,write=True)
    add_batch(db,wdb,keys,creds,reader,writer,key,"resilience-after-target",clock)
    require(len(state(stage)["history_index"])==60,"PITR_POST_TARGET_ROWS")
    sql(stage,"SELECT pg_switch_wal();")
    wal=archive_target(stage,segment)
    manifest={"target":TARGET,"lsn":lsn,"base_manifest":base,"wal":wal,"receipts":receipts,"objects":objects,
              "table_sha":sha(canonical(before)),"generation":key.generation,"key_anchor":key.anchor}
    encrypted=seal(keys["backup"],"lab32/pitr-coordinated/v1",canonical(manifest));anchor=sha(encrypted)
    with private_dir(dest) as fd:
        write_at(fd,"target.enc",encrypted);os.fsync(fd)
        observed=read_at(fd,"target.enc",1024*1024)
        require(sha(observed)==anchor,"PITR_EXTERNAL_ANCHOR")
        m=strict_json(unseal(keys["backup"],"lab32/pitr-coordinated/v1",observed));require(m==manifest,"PITR_MANIFEST")
        for t,a in m["receipts"].items():parse(read_at(fd,t+".receipt.json",1024*1024),a,keys["audit"])
    actual=sh(stage,f'cd {P}/sealed; sha256sum * | sort -k2').decode()
    require(hashes(actual,segment)==m["wal"],"PITR_WAL_DIGEST")
    require(sh(stage,f'pg_verifybackup {P}/candidate >/dev/null; sha256sum {P}/candidate/backup_manifest | cut -d" " -f1').decode().strip()==m["base_manifest"],"PITR_BASE_DIGEST")
    captured=time.monotonic()-started
    print("PITR_TARGET_SEALED",flush=True)
    f.stop(0);f.stop(1);restore_start=time.monotonic()
    try:
        sh(stage,f'''
cat >> {P}/candidate/postgresql.auto.conf <<'CONF'
listen_addresses = ''
unix_socket_directories = '{P}/socket'
unix_socket_permissions = 0700
port = 55500
archive_mode = off
restore_command = 'cp {P}/sealed/%f %p'
recovery_target_name = '{TARGET}'
recovery_target_action = 'pause'
hot_standby = on
CONF
touch {P}/candidate/recovery.signal
pg_ctl -D {P}/candidate -l {P}/candidate.log -w -t 45 start >/dev/null
''',90)
        for _ in range(50):
            try:
                if sql(stage,"SELECT pg_get_wal_replay_pause_state();",True).strip()==b"paused":break
            except Exception:pass
            time.sleep(.5)
        else:raise ValueError("PITR_PAUSE")
        require(sql(stage,"SELECT pg_is_in_recovery() AND pg_last_wal_replay_lsn()>='"+lsn+"'::pg_lsn;",True).strip()==b"t","PITR_TARGET_REPLAY")
        after=state(stage,True)
        require(after==before and sha(canonical(after))==m["table_sha"],"PITR_EXACT_TABLES")
        for obj in m["objects"]:
            t,bid=obj["tenant"],obj["batch"];blob=store.get(t,bid)
            require(sha(blob)==obj["sha256"] and len(blob)==obj["bytes"],"PITR_RESTORED_BLOB")
            b=checked(svc,t,next(x for x in after["history_batch"] if x["tenant"]==t and x["batch_id"]==bid))
            rows=decoded(svc,t,b,blob,key)
            actual=[tuple(x[k] for k in LOC) for x in after["history_index"] if x["tenant"]==t and x["batch_id"]==bid]
            require(actual==[tuple(x[k] for k in LOC) for x in rows],"PITR_LOCATORS")
        require(sql(stage,"SHOW transaction_read_only;",True).strip()==b"on","PITR_READ_ONLY")
        try:sql(stage,"UPDATE lab32.system_state SET status='LAB_READY' WHERE id=1;",True)
        except Exception:pass
        else:raise ArchiveError("PITR_WRITE_ACCEPTED")
        elapsed=time.monotonic()-restore_start
        require(len(state(stage)["history_index"])==60,"PITR_SOURCE_UNCHANGED")
    finally:
        try:sh(stage,f'if [[ -f {P}/candidate/postmaster.pid ]]; then pg_ctl -D {P}/candidate -m fast -w -t 45 stop >/dev/null; fi',65)
        finally:f.start(0);f.start(1)
    return {"pitr_base_verified":True,"pitr_wal_segments":len(wal),"pitr_target_rows":54,"pitr_after_excluded":6,
            "pitr_exact_tables":len(TABLES),"pitr_objects_verified":len(objects),"pitr_paused_no_promotion":True,
            "pitr_snapshot_wal_seconds":round(captured,6),"pitr_restore_validation_seconds":round(elapsed,6)}
