"""LAB32 v1.9: orquestador de staging descartable, local y con fases fail-closed.

No instala paquetes, no solicita sudo, no usa contextos Docker remotos ni down -v.
Todas las rutas secretas tienen patrón .lab32-* y están excluidas de Git.
"""
import argparse
import contextlib
import fcntl
import json
import os
import re
import secrets
import shutil
import socket
import ssl
import stat
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import quote

from .agent_client import private_read,persist
from .cli import setup,credentials_path
from .crypto import validate_keyring,write_private
from .log_reader import private_dir
from .pg_siem_worker import prepare_audit,read_dsn
from .tls_lab import generate

MODULE=Path(__file__).resolve().parents[1]
COMPOSE=MODULE/"compose.staging.yaml"
SQL=MODULE/"infra/postgres"
MIGRATIONS=("00-roles.sql","01-schema.sql","03-v2-identities.sql","05-v3-mfa.sql","07-v4-agents.sql","09-v5-soc.sql",
            "11-v6-siem.sql","13-v7-siem-origin.sql","15-v8-siem-runtime.sql","17-v9-siem-scale.sql")
CONTRACTS=("02-rls-contract.sql","04-v2-contract.sql","06-v3-mfa-contract.sql","08-v4-agent-contract.sql",
           "10-v5-soc-contract.sql","12-v6-siem-contract.sql","14-v7-origin-contract.sql","16-v8-runtime-contract.sql","18-v9-scale-contract.sql")
STATES={"prepared","bootstrapping","bootstrapped","validating","starting","started","stopped","hold"}
MARKER="stage.json"
API="https://127.0.0.1:8443"
PROM="http://127.0.0.1:19090"
GRAFANA="http://127.0.0.1:13000"

class Hold(RuntimeError):pass

def check(condition,code):
    if not condition:raise Hold(code)

def diagnostic(phase,exc):
    """Vocabulario acotado. Nunca imprime mensaje, DSN, SQL o valores de excepción."""
    name=type(exc).__name__
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{0,64}",name):name="Exception"
    state=getattr(exc,"sqlstate",None)
    code=state if isinstance(state,str) and re.fullmatch(r"[A-Z0-9]{5}",state) else "NONE"
    return Hold(f"{phase}:{name}:SQLSTATE={code}")

def path_for(raw):
    p=Path(raw).absolute()
    if p.parent.resolve()!=MODULE or not re.fullmatch(r"\.lab32-stage(?:-[a-z0-9-]{1,32})?",p.name):
        raise Hold("STAGE_PATH")
    if p.is_symlink() or ":" in str(p) or "\n" in str(p):raise Hold("STAGE_PATH")
    return p

def parse_marker(value):
    check(isinstance(value,dict) and set(value)=={"version","project","state","native","restore","smoke"},"MARKER")
    check(type(value["version"]) is int and value["version"]==1 and isinstance(value["project"],str)
          and re.fullmatch(r"lab32s-[a-f0-9]{12}",value["project"]) and value["state"] in STATES
          and all(type(value[k]) is bool for k in ("native","restore","smoke")),"MARKER")
    return value.copy()

def dsn(role,password,host,port):
    check(role in ("lab32_runtime","lab32_bootstrap","lab32_worker_runtime") and isinstance(password,str)
          and re.fullmatch(r"[A-Za-z0-9_-]{24,100}",password),"STAGE_SECRET")
    check((host,port) in (("db",5432),("127.0.0.1",55432)),"STAGE_ENDPOINT")
    return f"postgresql://{role}:{quote(password,safe='')}@{host}:{port}/lab32".encode()

def dashboard():
    source=json.loads((MODULE/"infra/observabilidad/grafana-siem.json").read_text())
    source.pop("__inputs",None)
    for p in source["panels"]:
        p["datasource"]={"type":"prometheus","uid":"lab32-prometheus"}
        for target in p["targets"]:target["datasource"]=p["datasource"].copy()
    source.pop("id",None)
    return source

def prepare(raw):
    root=path_for(raw)
    root.mkdir(mode=0o700,exist_ok=False)
    with private_dir(root):
        for sub in ("metrics","prometheus","grafana","dashboards"):(root/sub).mkdir(mode=0o700)
        passwords={k:secrets.token_urlsafe(32) for k in ("pg-admin","grafana-admin","api","worker","seed")}
        for k in ("pg-admin","grafana-admin"):write_private(root/k,passwords[k].encode())
        for filename,role,key,host,port in (
            ("api-compose.dsn","lab32_runtime","api","db",5432),("api-host.dsn","lab32_runtime","api","127.0.0.1",55432),
            ("worker-compose.dsn","lab32_worker_runtime","worker","db",5432),("worker-host.dsn","lab32_worker_runtime","worker","127.0.0.1",55432),
            ("seed-host.dsn","lab32_bootstrap","seed","127.0.0.1",55432)):
            write_private(root/filename,dsn(role,passwords[key],host,port))
        generate(root/"tls")
        # Provisioned dashboard must be concrete, not Grafana import placeholder.
        write_private(root/"dashboards/lab32.json",json.dumps(dashboard(),ensure_ascii=False).encode())
        marker={"version":1,"project":"lab32s-"+secrets.token_hex(6),"state":"prepared","native":False,"restore":False,"smoke":False}
        write_private(root/MARKER,json.dumps(marker,sort_keys=True).encode())
    return {"state":"prepared","project":marker["project"],"credentials":"private root; not printed"}

def local_socket():
    candidates=(Path(f"/run/user/{os.getuid()}/docker.sock"),Path("/var/run/docker.sock"))
    for p in candidates:
        try:
            if stat.S_ISSOCK(p.stat().st_mode):return str(p)
        except OSError:pass
    raise Hold("LOCAL_DOCKER_SOCKET_UNAVAILABLE")

def preflight():
    result={"scope":"local_vm","python":sys.version.split()[0],"nonroot":os.getuid()!=0,
            "linux":sys.platform.startswith("linux"),"docker_cli":bool(shutil.which("docker"))}
    try:local_socket();result["local_docker_socket"]=True
    except Hold:result["local_docker_socket"]=False
    try:import psycopg;result["psycopg"]=psycopg.__version__
    except ImportError:result["psycopg"]=None
    result["ready_for_bootstrap"]=all(result[k] for k in ("nonroot","linux","docker_cli","local_docker_socket","psycopg"))
    return result

class Stage:
    def __init__(self,root,marker):
        self.root=path_for(root);self.marker=parse_marker(marker)
    @classmethod
    @contextlib.contextmanager
    def open(cls,raw):
        root=path_for(raw)
        with private_dir(root) as fd:
            lock=os.open(".lock",os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW|os.O_CLOEXEC,0o600,dir_fd=fd)
            try:
                st=os.fstat(lock)
                check(stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and st.st_nlink==1 and not st.st_mode&0o077,"STAGE_LOCK")
                fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
                yield cls(root,json.loads(private_read(root/MARKER,4096)))
            finally:os.close(lock)
    def save(self,**changes):
        self.marker=parse_marker({**self.marker,**changes})
        persist(self.root/MARKER,self.marker)
    def allowed(self,*states):check(self.marker["state"] in states,"STAGE_PHASE")
    def env(self):
        # Explicit local socket and project; remove environment controls that can target a remote daemon.
        env={k:v for k,v in os.environ.items() if not k.startswith(("DOCKER_","COMPOSE_","LAB32_"))}
        env.update(LAB_UID=str(os.getuid()),LAB_GID=str(os.getgid()),LAB32_STAGE_ROOT=str(self.root))
        return env
    def run(self,*args,data=None,timeout=180):
        cmd=["docker","--host","unix://"+local_socket(),"compose","--project-name",self.marker["project"],"-f",str(COMPOSE),*args]
        try:
            r=subprocess.run(cmd,input=data,capture_output=True,timeout=timeout,env=self.env(),cwd=MODULE)
        except (OSError,subprocess.TimeoutExpired) as exc:raise Hold("COMPOSE_COMMAND_FAILED") from None
        if r.returncode!=0:raise Hold("COMPOSE_COMMAND_FAILED") # no raw output/DSN in stdout
        return r.stdout
    def sql(self,role,db,body,timeout=120):
        check(role in ("postgres","lab32_runtime","lab32_worker_runtime") and db in ("lab32","postgres","lab32_restore_fixture"),"SQL_ENDPOINT")
        return self.run("exec","-T","db","psql","-X","-qAt","-U",role,"-d",db,"-v","ON_ERROR_STOP=1",data=body,timeout=timeout)
    def bootstrap(self):
        self.allowed("prepared")
        check(preflight()["ready_for_bootstrap"],"DEPENDENCIES")
        self.run("config","--quiet")
        self.save(state="bootstrapping")
        phase="DB_START"
        try:
            self.run("up","-d","--wait","--wait-timeout","120","db",timeout=180)
            # Fresh cluster required. Refuse an existing lab schema (never run migration twice).
            phase="FRESH_CLUSTER"
            check(self.sql("postgres","lab32",b"SELECT to_regnamespace('lab32') IS NULL;").strip()==b"t","CLUSTER_NOT_EMPTY")
            for name in MIGRATIONS:
                phase="MIGRATION_"+name[:2]
                self.sql("postgres","lab32",(SQL/name).read_bytes())
            phase="CREATE_LOGINS"
            from psycopg.conninfo import conninfo_to_dict
            role_specs=(("lab32_runtime","lab32_app","api-host.dsn"),("lab32_bootstrap","lab32_seed","seed-host.dsn"),
                        ("lab32_worker_runtime","lab32_worker","worker-host.dsn"))
            statements=[]
            for role,parent,file in role_specs:
                password=conninfo_to_dict(private_read(self.root/file,4096).decode())["password"]
                check(re.fullmatch(r"[A-Za-z0-9_-]{24,100}",password),"ROLE_SECRET")
                statements.append(f"CREATE ROLE {role} LOGIN IN ROLE {parent} NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS NOREPLICATION PASSWORD '{password}';")
            self.sql("postgres","lab32",("\n".join(statements)).encode())
            phase="HOST_DB_TCP"
            try:
                with socket.create_connection(("127.0.0.1",55432),timeout=5):pass
            except OSError:raise Hold("HOST_DB_PORT_UNREACHABLE") from None
            phase="SEED_HOST_CONNECTION_AND_INSERT"
            setup(self.root/"instance",self.root/"seed-host.dsn")
            phase="AUDIT_KEY"
            prepare_audit(self.root/"instance/keys.json",self.root/"worker-audit.json")
            phase="DISABLE_SEED"
            self.sql("postgres","lab32",b"ALTER ROLE lab32_bootstrap NOLOGIN; REVOKE lab32_seed FROM lab32_bootstrap;")
            (self.root/"seed-host.dsn").unlink()
            self.save(state="bootstrapped")
            return {"state":"bootstrapped","schema_pg":9,"bootstrap_disabled":True}
        except Exception as exc:
            self.save(state="hold")
            if isinstance(exc,Hold):raise Hold(phase+":"+str(exc)) from None
            raise diagnostic(phase,exc) from None
        except BaseException:
            self.save(state="hold");raise
    def native(self,batches=32):
        self.allowed("bootstrapped")
        check(not self.marker["native"],"NATIVE_ALREADY_RUN")
        self.save(state="validating")
        phase="SQL_CONTRACT"
        try:
            for name in CONTRACTS:
                phase="CONTRACT_"+name[:2]
                self.sql("lab32_runtime","lab32",(SQL/name).read_bytes())
            phase="CONTRACT_19"
            self.sql("lab32_worker_runtime","lab32",(SQL/"19-v9-worker-contract.sql").read_bytes())
            phase="PG_NATIVE_HARNESS"
            from .pg_siem_acceptance import run
            from .db import Database
            keys=validate_keyring(json.loads(private_read(self.root/"instance/keys.json",32768)))
            creds=json.loads(private_read(credentials_path(self.root/"instance"),32768))
            result=run(Database(dsn=read_dsn(self.root/"api-host.dsn","lab32_runtime")),
                       Database(dsn=read_dsn(self.root/"worker-host.dsn")),keys,creds,
                       self.root/"worker-host.dsn",self.root/"worker-audit.json",batches)
            self.save(state="bootstrapped",native=True)
            return result
        except Exception as exc:
            self.save(state="hold")
            if isinstance(exc,Hold):raise Hold(phase+":"+str(exc)) from None
            raise diagnostic(phase,exc) from None
        except BaseException:self.save(state="hold");raise
    def performance(self,profile="standard",mode="pool"):
        self.allowed("bootstrapped")
        check(not self.marker["native"] and not self.marker["restore"],"PERF_FRESH_FIXTURE")
        from .performance import pg_fixture
        self.save(state="validating")
        try:
            result=pg_fixture(self.root,profile,mode)
            # This fixture has been consumed by load. Never mark native/restore passed.
            self.save(state="hold")
            return {**result,"fixture_consumed":True}
        except BaseException:self.save(state="hold");raise
    def archive(self):
        """Consume únicamente fixture PG fresco; nunca modifica producción."""
        self.allowed("bootstrapped")
        check(not self.marker["native"] and not self.marker["restore"],"ARCHIVE_FRESH_FIXTURE")
        from .archive_acceptance import postgres_fixture
        self.save(state="validating")
        try:return {**postgres_fixture(self.root),"fixture_consumed":True}
        finally:self.save(state="hold")
    def history(self):
        """Extensión y aceptación real exclusivamente en fixture fresco; no promoción."""
        self.allowed("bootstrapped")
        check(not self.marker["native"] and not self.marker["restore"],"HISTORY_FRESH_FIXTURE")
        from .history_store import prepare_storage
        from .history_acceptance import pg_fixture
        self.save(state="validating")
        try:
            self.sql("postgres","lab32",(SQL/"21-history-v1.sql").read_bytes())
            prepare_storage(self.root/"instance")
            return {**pg_fixture(self.root),"fixture_consumed":True}
        finally:self.save(state="hold")
    def resilience(self):
        """Stop/recover ONLY the DB belonging to this disposable Compose project."""
        self.allowed("started")
        check(self.marker["smoke"],"SMOKE_REQUIRED")
        import httpx
        from .staging_local import smoke_http,wait_for
        ctx=ssl.create_default_context(cafile=str(self.root/"tls/ca.pem"))
        before=self.sql("postgres","lab32",b"SELECT count(*) FROM lab32.siem_events;").strip()
        try:
            began=time.monotonic()
            self.run("stop","db",timeout=60)
            with httpx.Client(verify=ctx,trust_env=False,timeout=8) as c:
                down=c.get(API+"/ready")
                check(down.status_code==503,"READY_MUST_FAIL_CLOSED")
                check(c.get(API+"/live").status_code==200,"API_PROCESS_DOWN")
            # Wait for a real Prometheus alert and verify delivery to the internal
            # Alertmanager state API. Its receiver has no notification integration.
            def firing():
                with httpx.Client(trust_env=False,timeout=3) as c:
                    rows=c.get(PROM+"/api/v1/alerts").json()["data"]["alerts"]
                    return any(x["labels"]["alertname"]=="Lab32SiemWorkerSnapshotStale" and x["state"]=="firing" for x in rows)
            wait_for(firing,100,"STALE_ALERT_NOT_FIRING")
            def received():
                raw=self.run("exec","-T","api","python","-c",
                    "import urllib.request; print(urllib.request.urlopen('http://alertmanager:9093/api/v2/alerts',timeout=3).read().decode())",timeout=10)
                return any(x["labels"]["alertname"]=="Lab32SiemWorkerSnapshotStale" for x in json.loads(raw))
            wait_for(received,40,"ALERTMANAGER_NOT_RECEIVED")
            fault_hold=time.monotonic()-began
            recovery_begin=time.monotonic()
            self.run("up","-d","--wait","--wait-timeout","120","db",timeout=180)
            # Worker may have exited rather than spin on failures. Explicit operator recovery.
            self.run("up","-d","worker",timeout=120)
            self.verify()
            after=self.sql("postgres","lab32",b"SELECT count(*) FROM lab32.siem_events;").strip()
            check(before==after,"ROW_LOSS_AFTER_RESTART")
            result=smoke_http(API,self.root/"tls/ca.pem",credentials_path(self.root/"instance"),"stage-recovery")
            return {"outage_observed":True,"ready_503":True,"live_200":True,
                    "row_count_preserved":True,"rows_before":int(before),"rows_after":int(after),
                    "new_smoke":result,"prometheus_stale_alert_fired":True,"alertmanager_received":True,
                    "external_notifications":False,"intentional_outage_seconds":round(fault_hold,3),
                    "operator_recovery_seconds":round(time.monotonic()-recovery_begin,3),
                    "observed_recovery_seconds":round(time.monotonic()-began,3),
                    "automatic_failover":False}
        except BaseException:self.save(state="hold");raise
    def restore_check(self):
        """Dump/restore separate DB, no promotion. Fixture only; no destructive cleanup."""
        self.allowed("bootstrapped")
        check(self.marker["native"] and not self.marker["restore"],"RESTORE_PHASE")
        self.save(state="validating")
        try:
            # DB is fresh, app and workers have not started. Only synthetic data.
            count=b"SELECT (SELECT count(*) FROM lab32.siem_events),(SELECT count(*) FROM lab32.siem_event_keys),(SELECT count(*) FROM lab32.soc_incidents);"
            before=self.sql("postgres","lab32",count).strip()
            archive=self.run("exec","-T","db","pg_dump","-U","postgres","-Fc","--no-password","-d","lab32",timeout=120)
            check(0<len(archive)<=32*1024*1024,"DUMP_LIMIT")
            self.sql("postgres","postgres",b"CREATE DATABASE lab32_restore_fixture TEMPLATE template0;")
            self.sql("postgres","postgres",b"REVOKE CONNECT ON DATABASE lab32_restore_fixture FROM PUBLIC,lab32_app,lab32_worker,lab32_seed,lab32_runtime,lab32_worker_runtime,lab32_bootstrap;")
            self.run("exec","-T","db","pg_restore","-U","postgres","--exit-on-error","--no-password","-d","lab32_restore_fixture",data=archive,timeout=180)
            self.sql("postgres","lab32_restore_fixture",b"UPDATE lab32.system_state SET status='RESTORE_PENDING' WHERE id=1;")
            after=self.sql("postgres","lab32_restore_fixture",count).strip()
            check(before==after,"RESTORE_COUNT")
            check(self.sql("postgres","lab32_restore_fixture",b"SELECT status FROM lab32.system_state WHERE id=1;").strip()==b"RESTORE_PENDING","RESTORE_GATE")
            check(self.sql("postgres","lab32_restore_fixture",b"SELECT has_database_privilege('lab32_runtime','lab32_restore_fixture','CONNECT') OR has_database_privilege('lab32_worker_runtime','lab32_restore_fixture','CONNECT');").strip()==b"f","RESTORE_CONNECT")
            check(self.sql("postgres","lab32",b"SELECT status FROM lab32.system_state WHERE id=1;").strip()==b"LAB_READY","SOURCE_CHANGED")
            self.save(state="bootstrapped",restore=True)
            return {"restore":"quarantined_fixture","count_match":True,"runtime_connect_denied":True,"source_ready":True,"archive_bytes":len(archive)}
        except BaseException:self.save(state="hold");raise
    def up(self):
        self.allowed("bootstrapped","stopped","started")
        check(self.marker["native"] and self.marker["restore"],"NATIVE_AND_RESTORE_REQUIRED")
        self.save(state="starting")
        try:
            self.run("up","-d","--build","--wait","--wait-timeout","180",timeout=600)
            self.save(state="started")
            return {"state":"started","note":"run verify; compose wait is not functional acceptance"}
        except BaseException:self.save(state="hold");raise
    def verify(self):
        self.allowed("started")
        import httpx
        ctx=ssl.create_default_context(cafile=str(self.root/"tls/ca.pem"))
        auth=("lab32admin",private_read(self.root/"grafana-admin",512).decode())
        deadline=time.monotonic()+90
        while time.monotonic()<deadline:
            try:
                with httpx.Client(verify=ctx,trust_env=False,timeout=3) as c:
                    api=c.get(API+"/ready")
                    page=c.get(API+"/")
                    prom=c.get(PROM+"/api/v1/query",params={"query":'lab32_siem_snapshot_fresh{job="lab32_siem_worker"}'})
                    graf=c.get(GRAFANA+"/api/dashboards/uid/lab32-siem-workers",auth=auth)
                    data=prom.json()["data"]["result"]
                    panels=graf.json()["dashboard"]["panels"]
                    if api.status_code==200 and page.status_code==200 and len(data)==1 and data[0]["value"][1]=="1" and graf.status_code==200 and len(panels)==6:
                        return {"api_https_ready":True,"frontend_http":True,"prometheus_worker_fresh":True,"grafana_provisioned_panels":6,"visual_render":False}
            except (httpx.HTTPError,ValueError,KeyError,TypeError):pass
            time.sleep(2)
        raise Hold("RUNTIME_ACCEPTANCE")
    def smoke(self):
        self.allowed("started");check(not self.marker["smoke"],"SMOKE_ALREADY_RUN")
        from .staging_local import smoke_http
        try:
            result=smoke_http(API,self.root/"tls/ca.pem",credentials_path(self.root/"instance"),"stage-smoke")
            self.save(smoke=True)
            return result
        except BaseException:self.save(state="hold");raise
    def browser(self):
        self.allowed("started")
        check(self.marker["smoke"],"SMOKE_REQUIRED")
        from .browser_acceptance import run
        try:return run(self.root)
        except BaseException:self.save(state="hold");raise
    def stop(self):
        self.run("stop",timeout=180)
        if self.marker["state"] in ("started","bootstrapped","stopped"):self.save(state="stopped")
        return {"state":self.marker["state"],"volumes_preserved":True}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=["preflight","prepare","bootstrap","native","restore-check","up","verify","smoke","performance","archive","history","resilience","browser","stop","status"])
    p.add_argument("--root",default=".lab32-stage")
    p.add_argument("--authorized-disposable-linux-vm",action="store_true")
    p.add_argument("--batches-per-tenant",type=int,choices=range(1,65),default=32)
    p.add_argument("--profile",choices=("smoke","medium","standard"),default="standard")
    p.add_argument("--mode",choices=("direct","pool"),default="pool")
    a=p.parse_args()
    if a.action=="preflight":print(json.dumps(preflight(),sort_keys=True));return 0
    if os.getuid()==0 or not sys.platform.startswith("linux") or not a.authorized_disposable_linux_vm:p.error("VM Linux propia, descartable, no root")
    try:
        if a.action=="prepare":out=prepare(a.root)
        else:
            with Stage.open(a.root) as stage:
                if a.action=="status":out=stage.marker
                elif a.action=="native":out=stage.native(a.batches_per_tenant)
                elif a.action=="performance":out=stage.performance(a.profile,a.mode)
                else:out=getattr(stage,a.action.replace("-","_"))()
        print(json.dumps(out,sort_keys=True));return 0
    except Hold as exc:print("HOLD_STAGE: "+str(exc),flush=True);return 1
    except Exception as exc:print("HOLD_STAGE: "+str(diagnostic("GENERAL",exc)),flush=True);return 1
if __name__=="__main__":raise SystemExit(main())
