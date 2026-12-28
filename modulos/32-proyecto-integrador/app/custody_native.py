"""Aceptación S3 real. Dos MinIO descartables, puertos loopback, credenciales restringidas.
No se conecta a servicios externos S3 ni modifica instancias existentes.
La imagen histórica community es sólo fixture de protocolo, no recomendación de despliegue.
"""
import argparse
import contextlib
from datetime import datetime,timezone,timedelta
import json
import os
from pathlib import Path
import secrets
import socket
import stat
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

from .agent_client import private_read
from .archive_acceptance import exact
from .archive_tiers import require,ArchiveError,strict_json,MAX_BLOB,write_at,read_at
from .backup import ledger_export
from .cli import setup,credentials_path
from .crypto import canonical,validate_keyring,write_private,sha,seal,unseal
from .custody import ENDPOINTS,Unavailable,object_key,identity
from .custody_binding import bind_sqlite
from .custody_backup import create_bundle,restore_bundle
from .db import Database
from .history import History,drain,scrub,checked,decoded,LOC
from .history_schema import install_sqlite,TENANTS
from .history_store import load_storage,Store
from .log_reader import private_dir
from .performance import run
from .pg_siem_worker import WorkerService,read_dsn,load_audit,verify_role
from .service import Service,Rechazo
from .siem import tick_tenant
from .staging import Stage,SQL

MINIO_VERSION="RELEASE.2025-10-15T17-29-55Z"
MC_VERSION="RELEASE.2025-04-16T18-13-26Z"
BIN=Path(__file__).resolve().parents[1]/".lab32-bin"
def sdk(endpoint,access,secret):
    import boto3
    from botocore.config import Config
    return boto3.client("s3",endpoint_url=endpoint,aws_access_key_id=access,aws_secret_access_key=secret,
        region_name="us-east-1",config=Config(signature_version="s3v4",s3={"addressing_style":"path"},
            connect_timeout=1,read_timeout=3,retries={"total_max_attempts":1},proxies={},
            request_checksum_calculation="when_required",response_checksum_validation="when_required"))

class Fixture:
    def __init__(self,root):
        self.root=Path(root);self.processes=[None,None];self.admin=[];self.creds=[]
        self.paths=[self.root/"minio-a",self.root/"minio-b"]
    def binary(self,name,version):
        p=BIN/name;st=p.lstat()
        require(stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and not st.st_mode&0o022,"FIXTURE_BINARY")
        r=subprocess.run([str(p),"--version"],capture_output=True,timeout=10)
        require(r.returncode==0,"FIXTURE_BINARY_VERSION")
        if version.encode() not in r.stdout:
            # go install uses module pseudo-version rather than Makefile ldflags.
            commit={"minio":"9e49d5e","mc":"b00526b"}[name]
            info=subprocess.run(["go","version","-m",str(p)],capture_output=True,timeout=10)
            require(info.returncode==0 and any(line.startswith(b"\tmod\tgithub.com/minio/"+name.encode()+b"\t")
                    and commit.encode() in line for line in info.stdout.splitlines()),"FIXTURE_BINARY_VERSION")
        return str(p)
    def __enter__(self):
        try:
            self.minio=self.binary("minio",MINIO_VERSION);self.mc_bin=self.binary("mc",MC_VERSION)
            for i,endpoint in enumerate(ENDPOINTS):
                user="root-"+secrets.token_hex(12);secret=secrets.token_hex(32)
                self.creds.append((user,secret));self.admin.append(sdk(endpoint,user,secret))
                self.paths[i].mkdir(mode=0o700)
                self.start(i)
            print("CUSTODY_MINIO_READY",flush=True);return self
        except BaseException:
            self.close();raise
    def wait(self,i):
        for _ in range(60):
            require(self.processes[i] is not None and self.processes[i].poll() is None,"MINIO_EXIT")
            try:self.admin[i].list_buckets();return
            except Exception:time.sleep(.5)
        raise RuntimeError("MINIO_READY")
    def close(self):
        for i in range(2):self.stop(i)
    def __exit__(self,*exc):self.close()
    def stop(self,i):
        p=self.processes[i]
        if p is not None:
            if p.poll() is None:
                p.terminate()
                try:p.wait(timeout=8)
                except subprocess.TimeoutExpired:p.kill();p.wait(timeout=5)
            self.processes[i]=None
    def start(self,i):
        require(self.processes[i] is None,"REPLICA_ALREADY_STARTED")
        for port in (59001+i,59101+i):
            with socket.socket() as check:
                check.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1);check.bind(("127.0.0.1",port))
        user,secret=self.creds[i]
        # Do not inherit AWS or MinIO credential/config environment from runner.
        env={"PATH":os.environ.get("PATH","/usr/bin:/bin"),"HOME":str(self.root),
             "MINIO_ROOT_USER":user,"MINIO_ROOT_PASSWORD":secret,"MINIO_UPDATE":"off","MINIO_BROWSER":"off"}
        self.processes[i]=subprocess.Popen([self.minio,"server","--quiet","--address","127.0.0.1:"+str(59001+i),
            "--console-address","127.0.0.1:"+str(59101+i),str(self.paths[i])],
            env=env,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        self.wait(i)
    def mc(self,i,*args,mount=None):
        user,secret=self.creds[i]
        env={"PATH":os.environ.get("PATH","/usr/bin:/bin"),"HOME":str(self.root),
             "MC_HOST_lab":f"http://{user}:{secret}@127.0.0.1:{59001+i}"}
        # Policy is a private local path, no Docker mount needed.
        args=[str(mount) if x=="/policy.json" and mount else x for x in args]
        r=subprocess.run([self.mc_bin,"--config-dir",str(self.root/"mc-config"),*args],env=env,capture_output=True,timeout=30)
        require(r.returncode==0,"MC_POLICY")
        return r.stdout
    def provision(self,root):
        ns=secrets.token_hex(16);read=[];write=[]
        for i,endpoint in enumerate(ENDPOINTS):
            bucket="lab32-"+ns+"-"+("a","b")[i];admin=self.admin[i]
            admin.create_bucket(Bucket=bucket,ObjectLockEnabledForBucket=True)
            admin.put_object_lock_configuration(Bucket=bucket,ObjectLockConfiguration={
                "ObjectLockEnabled":"Enabled","Rule":{"DefaultRetention":{"Mode":"COMPLIANCE","Days":1}}})
            require(admin.get_bucket_versioning(Bucket=bucket).get("Status")=="Enabled","BUCKET_VERSIONING")
            conf=admin.get_object_lock_configuration(Bucket=bucket)["ObjectLockConfiguration"]
            require(conf["Rule"]["DefaultRetention"]["Mode"]=="COMPLIANCE","BUCKET_LOCK")
            for role,records in (("read",read),("write",write)):
                actions=["s3:GetObject","s3:GetObjectVersion","s3:GetObjectRetention"]
                if role=="write":actions.append("s3:PutObject")
                policy={"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":actions,"Resource":["arn:aws:s3:::"+bucket+"/*"]}]}
                policyname="lab32-"+ns[:12]+"-"+role
                path=self.root/(policyname+str(i)+".json");write_private(path,canonical(policy))
                access="lab32-"+secrets.token_hex(12);secret=secrets.token_hex(32)
                self.mc(i,"admin","policy","create","lab",policyname,"/policy.json",mount=path)
                self.mc(i,"admin","user","add","lab",access,secret)
                self.mc(i,"admin","policy","attach","lab",policyname,"--user",access)
                records.append({"endpoint":endpoint,"bucket":bucket,"access":access,"secret":secret})
        write_private(root/"history.key",secrets.token_hex(32).encode())
        write_private(root/"history.s3.read.json",canonical({"namespace":ns,"stores":read}))
        write_private(root/"history.s3.write.json",canonical({"namespace":ns,"stores":write}))
        return ns

def denied(fn,code,locked=False):
    from botocore.exceptions import ClientError
    try:fn()
    except ClientError as exc:
        status=exc.response["ResponseMetadata"]["HTTPStatusCode"]
        err=exc.response.get("Error",{})
        # Diagnostic only: numeric status and known S3 code, never raw response/credentials.
        import re
        safe_code=err.get("Code","")
        print("CUSTODY_DENIAL",code,status,safe_code if re.fullmatch(r"[A-Za-z0-9]{1,60}",safe_code) else "UNKNOWN",flush=True)
        if locked:
            # MinIO maps ErrObjectLocked to InvalidRequest/400, unlike AWS's AccessDenied.
            require(status==400 and err.get("Code")=="InvalidRequest"
                    and "WORM protected" in err.get("Message",""),code)
        else:
            require(status==403 and err.get("Code")=="AccessDenied",code)
    else:raise ArchiveError(code)

def proof(f,root,db,wdb,keys,creds,mode):
    run(db,wdb,keys,creds,"smoke",mode)
    reader,key=load_storage(root);writer,_=load_storage(root,write=True)
    s=Service(db,keys);w=s if mode=="sqlite" else WorkerService(wdb,keys["audit"])
    if mode!="sqlite":
        with wdb.tx() as c:verify_role(c)
    h=History(s,reader,key);expected={};tokens={};batchids={}
    for t in TENANTS:
        u=next(x for x in creds if x["login"]==t+"-manager")
        tokens[t]=s.login(u["login"],u["password"])["access_token"]
        expected[t]=exact(s,t);require(len(expected[t])==24,"HOT_COUNT")
        h.configure(tokens[t],0,900,128)
        with wdb.tx(True) as c:
            w.ready(c);c.tenant(t,True);require(tick_tenant(w,c,t)["pruned"]==24,"CAPTURE")
        require(h.status(tokens[t])["pending"]==24,"PENDING")
    # Secondary physically stopped, not a mocked error. Primary may publish; SQL must not confirm.
    f.stop(1)
    try:
        try:drain(w,"lab-a",writer,key)
        except (Unavailable,ArchiveError):pass
        else:raise ArchiveError("ONE_REPLICA_COMMIT")
        require(h.status(tokens["lab-a"])["pending"]==24 and h.status(tokens["lab-a"])["indexed"]==0,"OUTBOX_PRESERVED")
        with wdb.tx() as c:
            c.tenant("lab-a");batchids["lab-a"]=c.one("SELECT batch_id FROM history_batch WHERE tenant=? AND state='pending'",("lab-a",))["batch_id"]
        first=writer.primary.get("lab-a",batchids["lab-a"])
    finally:f.start(1)
    require(drain(w,"lab-a",writer,key)["rows"]==24,"RECOVER_COMMIT")
    require(reader.primary.get("lab-a",batchids["lab-a"])==first==reader.secondary.get("lab-a",batchids["lab-a"]),"CANONICAL_BYTES")
    # Concurrent retry with different randomized candidates cannot create new versions.
    import threading
    barrier=threading.Barrier(2)
    def race(_):return drain(w,"lab-b",writer,key,lambda phase:barrier.wait(15) if phase=="claimed" else None)
    with ThreadPoolExecutor(2) as pool:replays=list(pool.map(race,range(2)))
    require(sum(not x["replay"] for x in replays)==1 and all(x["rows"]==24 for x in replays),"RACE")
    with wdb.tx() as c:
        c.tenant("lab-b");batchids["lab-b"]=c.one("SELECT batch_id FROM history_batch WHERE tenant=?",("lab-b",))["batch_id"]
    # Real version inventory and deny explicit version deletion as bucket admin.
    for i,store in enumerate((reader.primary,reader.secondary)):
        admin=f.admin[i];writer_client=(writer.primary,writer.secondary)[i].client
        for t,b in batchids.items():
            name=object_key(t,b);bucket=store.bucket
            versions=admin.list_object_versions(Bucket=bucket,Prefix=name)
            ids=[x["VersionId"] for x in versions.get("Versions",[]) if x["Key"]==name]
            require(len(ids)==1 and not versions.get("DeleteMarkers"),"EXACTLY_ONE_VERSION")
            original=store.get(t,b)
            denied(lambda:admin.delete_object(Bucket=bucket,Key=name,VersionId=ids[0]),"COMPLIANCE_DELETE",locked=True)
            denied(lambda:writer_client.delete_object(Bucket=bucket,Key=name,VersionId=ids[0]),"RUNTIME_DELETE")
            denied(lambda:store.client.put_object(Bucket=bucket,Key=name+"-forbidden",Body=b"synthetic"),"READER_WRITE")
            # An extension in COMPLIANCE is valid with admin rights. A forbidden
            # downgrade would exercise WORM, not necessarily the writer IAM policy.
            current=admin.get_object_retention(Bucket=bucket,Key=name,VersionId=ids[0])["Retention"]
            extension={"Mode":"COMPLIANCE","RetainUntilDate":current["RetainUntilDate"]+timedelta(days=1)}
            args={"Bucket":bucket,"Key":name,"VersionId":ids[0],"Retention":extension,"ChecksumAlgorithm":"SHA256"}
            denied(lambda:writer_client.put_object_retention(**args),"RUNTIME_RETENTION")
            require(admin.get_object_retention(Bucket=bucket,Key=name,VersionId=ids[0])["Retention"]==current,"RETENTION_UNCHANGED")
            # Same well-formed request with independent admin credential must succeed.
            admin.put_object_retention(**args)
            require(admin.get_object_retention(Bucket=bucket,Key=name,VersionId=ids[0])["Retention"]==extension,"ADMIN_RETENTION_EXTENSION")
            after=admin.list_object_versions(Bucket=bucket,Prefix=name)
            require([v["VersionId"] for v in after.get("Versions",[]) if v["Key"]==name]==ids
                    and not after.get("DeleteMarkers") and store.get(t,b)==original,"WORM_BYTES_PRESERVED")
    for t in TENANTS:
        actual=h.search(tokens[t],limit=50)["events"]
        require([{k:v for k,v in r.items() if k not in ("integrity","tier")} for r in reversed(actual)]==
                [{k:v for k,v in r.items() if k not in ("tenant","tag")} for r in expected[t]],"EXACT_ROWS")
        require(scrub(w,t,reader,key)["verified_archived"]==24,"STRICT_SCRUB")
    print("CUSTODY_NATIVE_LOCK_AND_REPLAY",flush=True)
    # Reader fails over only on transport; scrub must fail while a replica is down.
    f.stop(0)
    try:
        require(len(h.search(tokens["lab-a"],limit=50)["events"])==24,"DEGRADED_READ")
        try:scrub(w,"lab-a",reader,key)
        except Unavailable:pass
        else:raise ArchiveError("STRICT_SCRUB_DURING_OUTAGE")
    finally:f.start(0)
    out={"backend":mode,"exact_rows":48,"two_copies":True,"single_version_per_object":True,
         "secondary_outage_preserved_pending":True,"primary_outage_read":True,"strict_scrub_rejected_outage":True,
         "admin_version_delete_denied":True,"writer_delete_retention_denied":True,"reader_write_denied":True,"concurrent_replay":True}
    if mode=="sqlite":
        bundle=root.parent/"backup";candidate=root.parent/"candidate"
        b=create_bundle(db,keys,key,reader,bundle)
        ledger=ledger_export(db,keys)
        f.stop(0);f.stop(1)
        try:r=restore_bundle(bundle,candidate,b["anchor"],ledger,keys,key)
        finally:f.start(0);f.start(1)
        require(r["state"]=="RESTORE_PENDING" and sum(v["verified_archived"] for v in r["counts"].values())==48,"OFFLINE_RESTORE")
        out["sqlite_restore_offline"]=True;out["restored_rows"]=48
    return out,reader,key

def pg_restore_fixture(f,stage,root,reader,key,keys):
    """Sólo fixture detenido (sin API/worker). Dump lógico + copias exactas + ancla externa.
    Sin promoción ni restore genérico de datos empresariales.
    """
    def state(db):
        # Exact equality, not just counts. Fixed tables and ORDER BY all logical identities.
        queries={"history_policy":"tenant","history_batch":"tenant,batch_id","history_outbox":"tenant,event_no",
                 "history_index":"tenant,event_no","history_custody":"id","siem_events":"tenant,event_no","audit":"tenant,seq"}
        return {table:json.loads(stage.sql("postgres",db,("SELECT COALESCE(jsonb_agg(to_jsonb(x) ORDER BY "+order+"),'[]'::jsonb) FROM lab32."+table+" x;").encode()))
                for table,order in queries.items()}
    before=state("lab32")
    require(not before["history_outbox"],"PG_PENDING_FIXTURE")
    require(stage.sql("postgres","lab32",b"SELECT (SELECT count(*) FROM lab32.docs)+(SELECT count(*) FROM lab32.suppressions);").strip()==b"0","PG_SYNTHETIC_EMPTY_DOCS")
    dest=root/"coordinated";dest.mkdir(mode=0o700);(dest/"objects").mkdir(mode=0o700)
    store=Store(dest/"objects");objects=[];svc=Service(Database(dsn=read_dsn(stage.root/"api-host.dsn","lab32_runtime")),keys)
    with contextlib.ExitStack() as stack:
        from .log_reader import private_dir
        fd=stack.enter_context(private_dir(dest/"objects"))
        for b in before["history_batch"]:
            b=checked(svc,b["tenant"],b);require(b["state"]=="committed","PG_BATCH")
            blob=reader.strict_view().get(b["tenant"],b["batch_id"])
            rows=decoded(svc,b["tenant"],b,blob,key)
            loc=[tuple(x[k] for k in LOC) for x in before["history_index"] if x["tenant"]==b["tenant"] and x["batch_id"]==b["batch_id"]]
            require(loc==[tuple(x[k] for k in LOC) for x in rows],"PG_LOCATOR")
            name=store.name(b["tenant"],b["batch_id"]);write_at(fd,name,blob)
            objects.append({"tenant":b["tenant"],"batch":b["batch_id"],"sha256":sha(blob),"rows":len(rows),"bytes":len(blob)})
        os.fsync(fd)
    dump=stage.run("exec","-T","db","pg_dump","-U","postgres","-Fc","--no-password","-d","lab32",timeout=120)
    require(0<len(dump)<=32*1024*1024,"PG_DUMP_BOUND")
    encrypted=seal(keys["backup"],"lab32/custody-pg-fixture/dump",dump)
    m={"version":1,"dump":{"sha":sha(encrypted),"bytes":len(encrypted)},"state_sha":sha(canonical(before)),"objects":objects}
    manifest=seal(keys["backup"],"lab32/custody-pg-fixture/manifest",canonical(m));anchor=sha(manifest)
    with private_dir(dest) as fd:
        write_at(fd,"dump.enc",encrypted);os.fsync(fd);write_at(fd,"manifest.enc",manifest);os.fsync(fd)
    # Both S3 stores can be absent: restore only from sealed dump and copied ciphertext.
    with private_dir(dest) as fd:
        actual=read_at(fd,"manifest.enc",1024*1024)
        require(sha(actual)==anchor,"PG_MANIFEST_ANCHOR")
        parsed=strict_json(unseal(keys["backup"],"lab32/custody-pg-fixture/manifest",actual))
        raw=read_at(fd,"dump.enc",32*1024*1024+64);require(parsed["dump"]=={"sha":sha(raw),"bytes":len(raw)},"PG_DUMP_ANCHOR")
    f.stop(0);f.stop(1)
    try:
        stage.sql("postgres","postgres",b"CREATE DATABASE lab32_restore_fixture TEMPLATE template0;")
        stage.sql("postgres","postgres",b"REVOKE CONNECT ON DATABASE lab32_restore_fixture FROM PUBLIC,lab32_app,lab32_worker,lab32_seed,lab32_runtime,lab32_worker_runtime,lab32_bootstrap;")
        stage.run("exec","-T","db","pg_restore","-U","postgres","--exit-on-error","--no-password","-d","lab32_restore_fixture",data=unseal(keys["backup"],"lab32/custody-pg-fixture/dump",raw),timeout=180)
        after=state("lab32_restore_fixture");require(before==after and sha(canonical(after))==parsed["state_sha"],"PG_RESTORE_EXACT")
        for obj in parsed["objects"]:
            blob=store.get(obj["tenant"],obj["batch"])
            require(sha(blob)==obj["sha256"] and len(blob)==obj["bytes"],"PG_RESTORE_OBJECT")
        stage.sql("postgres","lab32_restore_fixture",b"""BEGIN;
            UPDATE lab32.system_state SET status='RESTORE_PENDING' WHERE id=1;
            UPDATE lab32.sessions SET revoked=1;
            DELETE FROM lab32.mfa_pending; DELETE FROM lab32.mfa_recovery;
            DELETE FROM lab32.siem_stream; DELETE FROM lab32.agent_credentials;
            UPDATE lab32.assets SET enabled=0,revision=revision+1;
            DELETE FROM lab32.siem_runtime; DELETE FROM lab32.siem_collector_report;
            UPDATE lab32.siem_queue SET state='held',reason='restore_quarantine';
            UPDATE lab32.soc_incidents SET signal='unknown',revision=revision+1 WHERE workflow<>'resolved';
            COMMIT;""")
        require(stage.sql("postgres","lab32_restore_fixture",b"SELECT status FROM lab32.system_state WHERE id=1;").strip()==b"RESTORE_PENDING","PG_QUARANTINE")
        require(stage.sql("postgres","lab32_restore_fixture",b"SELECT has_database_privilege('lab32_runtime','lab32_restore_fixture','CONNECT') OR has_database_privilege('lab32_worker_runtime','lab32_restore_fixture','CONNECT');").strip()==b"f","PG_CONNECT")
        require(stage.sql("postgres","lab32",b"SELECT status FROM lab32.system_state WHERE id=1;").strip()==b"LAB_READY","PG_SOURCE")
    finally:f.start(0);f.start(1)
    return {"pg_restore_quarantined":True,"pg_exact_tables":len(after),"pg_objects_verified":len(objects),"pg_archive_bytes":len(encrypted)}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--pg-stage",action="store_true");p.add_argument("--resilience",action="store_true")
    p.add_argument("--authorized-disposable-linux-vm",action="store_true");a=p.parse_args()
    if os.getuid()==0 or not a.authorized_disposable_linux_vm:p.error("fixture Linux propio, no root")
    try:
        import boto3
        with tempfile.TemporaryDirectory(prefix="lab32-custody-") as tmp,Fixture(tmp) as f:
            tmp=Path(tmp)
            if not a.pg_stage:
                root=tmp/"instance";setup(root);db=Database(sqlite_path=root/"lab.db")
                install_sqlite(db);ns=f.provision(root);bind_sqlite(db,identity(ns))
                keys=validate_keyring(json.loads(private_read(root/"keys.json",32768)))
                creds=json.loads(private_read(credentials_path(root),32768))
                result,reader,key=proof(f,root,db,db,keys,creds,"sqlite")
                if a.resilience:
                    from .resilience_native import rotation,drift
                    extra,reader,key,_=rotation(f,root,db,db,keys,creds,reader,key)
                    result.update(extra);result.update(drift(f,db,keys,reader,key))
            else:
                with Stage.open(".lab32-stage") as stage:
                    stage.allowed("bootstrapped")
                    require(not stage.marker["native"] and not stage.marker["restore"],"PG_FRESH")
                    stage.save(state="validating")
                    try:
                        root=stage.root/"instance";stage.sql("postgres","lab32",(SQL/"21-history-v1.sql").read_bytes())
                        ns=f.provision(root)
                        stage.sql("postgres","lab32",("\\set custody_binding "+identity(ns)+"\n").encode()+(SQL/"22-history-custody.sql").read_bytes())
                        keys=validate_keyring(json.loads(private_read(root/"keys.json",32768)))
                        creds=json.loads(private_read(credentials_path(root),32768))
                        require(load_audit(stage.root/"worker-audit.json")==keys["audit"],"PG_AUDIT")
                        db=Database(dsn=read_dsn(stage.root/"api-host.dsn","lab32_runtime"));wk=Database(dsn=read_dsn(stage.root/"worker-host.dsn"))
                        result,reader,key=proof(f,root,db,wk,keys,creds,"direct")
                        # The stage is frozen; backup/copy and logical restore are test-only. No actual external endpoint.
                        if a.resilience:
                            from .resilience_native import rotation,drift
                            from .resilience_pg import prepare,recovery
                            base=prepare(stage)
                            extra,reader,key,clock=rotation(f,root,db,wk,keys,creds,reader,key,stage)
                            result.update(extra);result.update(recovery(f,stage,root,db,wk,keys,creds,reader,key,clock,base))
                            result.update(drift(f,db,keys,reader,key))
                        else:result.update(pg_restore_fixture(f,stage,tmp,reader,key,keys))
                    finally:stage.save(state="hold")
            print(json.dumps({**result,"boto3":boto3.__version__,"minio_fixture":MINIO_VERSION,"mc_fixture":MC_VERSION},sort_keys=True))
        return 0
    except ArchiveError as e:
        # Closed vocabulary from our own require() calls, not raw SDK/SQL errors.
        import re
        code=str(e)
        print("HOLD_CUSTODY_NATIVE: "+(code if re.fullmatch(r"[A-Z0-9_]{1,64}",code) else "ARCHIVE_ERROR"),flush=True);return 1
    except Exception as e:
        print("HOLD_CUSTODY_NATIVE: "+type(e).__name__,flush=True);return 1
if __name__=="__main__":raise SystemExit(main())
