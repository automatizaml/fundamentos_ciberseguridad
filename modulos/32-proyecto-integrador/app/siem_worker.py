"""Worker SQLite de aula: scheduling persistente, transacción por tenant y apagado ordenado."""
import argparse
import json
import os
import signal
import stat
import sqlite3
import threading
import time
from pathlib import Path
from .crypto import validate_keyring
from .db import Database
from .migrations import assert_schema
from .service import Service,Rechazo
from .siem import tick_tenant
from .soc import sweep_tenant

IDLE=10
BUSY=2
MAX_BACKOFF=120
MAX_TENANTS=100

def backoff(streak):
    return min(MAX_BACKOFF,5*2**min(max(streak-1,0),5))

def step(s,t,monotonic=time.monotonic):
    """Claim sin lease separado: comprobar vencimiento y ejecutar bajo el mismo lock SQL."""
    if s.db.dsn is not None:raise ValueError("SQLite lab only")
    with s.db.tx(True) as c:
        s.ready(c)
        c.tenant(t,True)
        return work_locked(s,c,t,monotonic)

def work_locked(s,c,t,monotonic=time.monotonic):
    """Common work contract: caller owns the tenant write lock and transaction."""
    now=s.now()
    if not c.one("SELECT id FROM tenants WHERE id=?",(t,)):raise ValueError("unknown tenant")
    c.execute("INSERT INTO siem_runtime(tenant) VALUES(?) ON CONFLICT(tenant) DO NOTHING",(t,))
    prior=c.one("SELECT * FROM siem_runtime WHERE tenant=?",(t,))
    if prior["last_attempt"] is not None and now<prior["last_attempt"]:
        return {"state":"clock"}
    if now<prior["next_due"]:return {"state":"not_due"}
    started=monotonic()
    c.execute("SAVEPOINT work_cycle")
    try:
        index=tick_tenant(s,c,t)
        soc=sweep_tenant(s,c,t)
        pending=c.one("SELECT count(*) n FROM siem_queue WHERE tenant=? AND state='pending'",(t,))["n"]
    except Exception as exc:
        # Savepoint rolls back indexing, pruning, evidence and SOC side effects, not schedule.
        # If rollback itself fails, full tx aborts and caller handles infrastructure failure.
        c.execute("ROLLBACK TO SAVEPOINT work_cycle")
        c.execute("RELEASE SAVEPOINT work_cycle")
        streak=min(prior["failure_streak"]+1,20)
        label="integrity" if isinstance(exc,Rechazo) and exc.code in ("siem_integrity","soc_integrity") else "processing"
        finished=max(now,s.now());duration=max(0,int((monotonic()-started)*1000))
        c.execute("""UPDATE siem_runtime SET next_due=?,last_attempt=?,last_failure=?,last_error=?,
                     failure_streak=?,failures=failures+1,last_duration_ms=? WHERE tenant=?""",
                  (finished+backoff(streak),finished,finished,label,streak,duration,t))
        return {"state":"failed","error":label}
    c.execute("RELEASE SAVEPOINT work_cycle")
    finished=max(now,s.now());duration=max(0,int((monotonic()-started)*1000))
    c.execute("""UPDATE siem_runtime SET next_due=?,last_attempt=?,last_success=?,last_error=NULL,
                 failure_streak=0,cycles=cycles+1,last_duration_ms=? WHERE tenant=?""",
              (finished+(BUSY if pending else IDLE),finished,finished,duration,t))
    return {"state":"ok","index":index,"soc":soc,"pending":pending}

def cycle(s,stop=None):
    """Cada tenant recibe como máximo un tick por vuelta; no mantener lock global entre tenants."""
    if s.db.dsn is not None:raise ValueError("SQLite lab only")
    with s.db.tx() as c:
        assert_schema(c);s.ready(c)
        tenants=[r["id"] for r in c.all("SELECT id FROM tenants ORDER BY id LIMIT 101")]
    if len(tenants)>MAX_TENANTS:raise ValueError("tenant cap")
    counts={"ok":0,"failed":0,"not_due":0,"clock":0,"busy":0,"events":0,"opened":0}
    for t in tenants:
        if stop is not None and stop.is_set():break
        try:result=step(s,t)
        except sqlite3.OperationalError as exc:
            if getattr(exc,"sqlite_errorcode",0)&255 not in (sqlite3.SQLITE_BUSY,sqlite3.SQLITE_LOCKED):raise
            counts["busy"]+=1;continue
        counts[result["state"]]+=1
        if result["state"]=="ok":
            counts["events"]+=result["index"]["events"]
            counts["opened"]+=result["index"]["opened"]+result["soc"]["opened"]
    return counts

def serve(s,stop,emit,rounds=None,poll=1.0,observe=None):
    """El reloj monotónico del Event.wait evita un bucle activo; no se duerme bajo transacción."""
    if not 0.1<=poll<=10:raise ValueError("poll range")
    n=0
    while not stop.is_set() and (rounds is None or n<rounds):
        result=cycle(s,stop);n+=1
        if observe is not None:observe(result)
        if rounds is not None or n==1 or n%60==0 or any(result[k] for k in ("failed","clock","busy","events","opened")):emit(result)
        if rounds is not None and n>=rounds:break
        stop.wait(poll)
    return n

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dir",type=Path,required=True)
    modes=p.add_mutually_exclusive_group(required=True)
    modes.add_argument("--once",action="store_true")
    modes.add_argument("--continuous",action="store_true")
    p.add_argument("--authorized-isolated-linux-vm",action="store_true")
    p.add_argument("--metrics-dir",type=Path,help="directorio privado existente; snapshot independiente del scraper")
    a=p.parse_args()
    if os.getuid()==0 or not a.authorized_isolated_linux_vm:p.error("sólo usuario sin privilegios en VM aislada propia autorizada")
    stop=threading.Event()
    for sig in (signal.SIGINT,signal.SIGTERM):signal.signal(sig,lambda *_:stop.set())
    try:
        from .log_reader import private_dir
        from .agent_client import private_read,AgentError
        with private_dir(a.dir):
            dbpath=a.dir/"lab.db";info=dbpath.lstat()
            if not stat.S_ISREG(info.st_mode) or info.st_uid!=os.getuid() or info.st_mode&0o077 or info.st_nlink!=1:raise ValueError("private DB required")
            svc=Service(Database(sqlite_path=dbpath),validate_keyring(json.loads(private_read(a.dir/"keys.json",32768))))
            from .siem_metrics import Snapshot
            with Snapshot.open(a.metrics_dir) as snapshot:
                serve(svc,stop,lambda d:print(json.dumps(d,sort_keys=True),flush=True),1 if a.once else None,observe=snapshot.record if snapshot else None)
        return 0
    except (Rechazo,AgentError,ValueError,KeyError,OSError,sqlite3.Error):
        print("HOLD_SIEM_WORKER: instancia, esquema, cuarentena o almacenamiento",flush=True);return 1
if __name__=="__main__":raise SystemExit(main())
