"""Aceptación local real, sin Docker: TLS, dos tenants, caída del worker y restore SQLite.

Sólo procesos hijos propios, datos sintéticos y sockets efímeros de loopback.
No usa TestClient, reloj simulado ni los endpoints manuales de procesamiento.
"""
import argparse
import contextlib
import json
import math
import os
import socket
import ssl
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import httpx

from .agent_client import private_read
from .backup import backup, ledger_export, restore_candidate
from .cli import setup, credentials_path
from .crypto import load_keyring
from .db import Database
from .service import Service
from .siem import validated_event
from .siem_model import scenario
from .tls_lab import generate

TENANTS=("lab-a","lab-b")

def require(ok,code):
    if not ok: raise RuntimeError(code)

def wait_for(predicate,timeout,code):
    deadline=time.monotonic()+timeout
    while True:
        if predicate(): return
        require(time.monotonic()<deadline,code)
        time.sleep(.2)

def client(base,ca,**kw):
    return httpx.Client(base_url=base,verify=ssl.create_default_context(cafile=str(ca)),
                        timeout=5,trust_env=False,follow_redirects=False,**kw)

def response(r,status):
    require(r.status_code==status,"HTTP_CONTRACT_"+str(r.status_code))
    return r.json()

class HttpFixture:
    def __init__(self,stack,base,ca,creds,label,n):
        records={r["login"]:r for r in json.loads(private_read(creds,32768))}
        self.managers={};self.agents={};self.latencies=[];self.last_ack=0
        self.machine=stack.enter_context(client(base,ca))
        for t in TENANTS:
            c=stack.enter_context(client(base,ca,headers={"Origin":base,"X-Lab32-Request":"1"}))
            user=records[t+"-manager"]
            response(c.post("/ui/api/login",json={k:user[k] for k in ("login","password")}),200)
            self.managers[t]=c
            self.agents[t]=[response(c.post("/ui/api/assets",json={"label":f"{label}-{i+1}"}),201) for i in range(n)]
    def wave(self,seq,name,replay=False):
        if seq>1:time.sleep(max(0,5.1-(time.monotonic()-self.last_ack)))
        for t in TENANTS:
            for asset in self.agents[t]:
                body=scenario(seq,int(time.time()),name).model_dump(mode="json")
                headers={"Authorization":"Agent "+asset["agent_token"]}
                start=time.perf_counter()
                ack=response(self.machine.post("/agent/v1/events",headers=headers,json=body),200)
                self.latencies.append((time.perf_counter()-start)*1000)
                require(ack["duplicate"] is False,"NEW_ACK")
                if replay:require(response(self.machine.post("/agent/v1/events",headers=headers,json=body),200)["duplicate"] is True,"REPLAY")
        self.last_ack=time.monotonic()
    def overview(self,t):
        return response(self.managers[t].get("/ui/api/siem"),200)
    def pending(self,t):
        return self.overview(t)["queue"].get("pending",{}).get("n",0)
    def events(self,t,aid):
        return response(self.managers[t].get("/ui/api/siem/events",params={"asset":aid,"limit":100}),200)["events"]
    def indexed(self,n):
        return all(len(self.events(t,a["id"]))==n for t in TENANTS for a in self.agents[t])
    def check_evidence(self,n):
        total=cases=0
        for t in TENANTS:
            other=TENANTS[1-TENANTS.index(t)]
            for asset in self.agents[t]:
                events=self.events(t,asset["id"])
                require(len(events)==n,"EVENT_COUNT")
                require(not self.events(other,asset["id"]),"TENANT_ISOLATION")
                for row in events:
                    detail=response(self.managers[t].get("/ui/api/siem/events/"+str(row["event_no"])),200)
                    require(detail["integrity"]=="verified_local","EVENT_HMAC")
                total+=len(events)
            info=self.overview(t)
            require(info["cases"]>0 and self.pending(t)==0,"SOC_OR_PENDING")
            cases+=info["cases"]
        return {"indexed_rows":total,"cases_visible":cases,"tenant_isolation":True,"hmac_verified":total,"pending":0}
    def latency(self):
        xs=sorted(self.latencies)
        return {f"ack_{name}_ms":round(xs[math.ceil(p*len(xs))-1],2) for name,p in (("p50",.5),("p95",.95),("max",1))}

def smoke_http(base,ca,creds,label):
    with contextlib.ExitStack() as stack:
        f=HttpFixture(stack,base,ca,creds,label,1)
        start=time.monotonic();f.wave(1,"auth_burst")
        wait_for(lambda:f.indexed(4),45,"SMOKE_INDEX")
        return {"scope":"compose_https",**f.check_evidence(4),**f.latency(),"elapsed_seconds":round(time.monotonic()-start,3)}

API_CHILD="""import sys,socket,uvicorn
from pathlib import Path
from app.api import create_app
from app.service import Service
from app.db import Database
from app.crypto import load_keyring
sock=socket.socket(fileno=int(sys.argv[1]))
root,tls=map(Path,sys.argv[2:4]);url=sys.argv[4]
app=create_app(Service(Database(sqlite_path=root/'lab.db'),load_keyring(root/'keys.json')),web_origins={url})
uvicorn.Server(uvicorn.Config(app,ssl_keyfile=str(tls/'server-key.pem'),ssl_certfile=str(tls/'server.pem'),access_log=False,log_level='critical')).run(sockets=[sock])
"""
EXPORT_CHILD="""import sys,socket
from pathlib import Path
from http.server import HTTPServer
from app.siem_metrics import handler
sock=socket.socket(fileno=int(sys.argv[1]))
server=HTTPServer(('127.0.0.1',0),handler(Path(sys.argv[2])/'siem-metrics.json'),bind_and_activate=False)
server.socket.close();server.socket=sock;server.server_address=sock.getsockname()
server.serve_forever()
"""

class Processes:
    def __init__(self):self.children=[]
    def start(self,args,fd=()):
        p=subprocess.Popen([sys.executable,*args],pass_fds=fd,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        self.children.append(p);return p
    def start_socket(self,code,args,scheme):
        with socket.socket() as sock:
            sock.bind(("127.0.0.1",0));sock.listen(128)
            url=f"{scheme}://127.0.0.1:{sock.getsockname()[1]}"
            p=self.start(["-c",code,str(sock.fileno()),*map(str,args),url],(sock.fileno(),))
        return p,url
    def worker(self,root,metrics):
        return self.start(["-m","app.siem_worker","--authorized-isolated-linux-vm","--dir",str(root),
                           "--metrics-dir",str(metrics),"--continuous"])
    def __enter__(self):return self
    def __exit__(self,*_):
        for p in reversed(self.children):
            if p.poll() is None:
                p.terminate()
                try:p.wait(5)
                except subprocess.TimeoutExpired:p.kill();p.wait(5)

def resources(p):
    require(p.poll() is None,"CHILD_EXITED")
    status=Path(f"/proc/{p.pid}/status").read_text()
    values={line.split(":")[0]:int(line.split()[1]) for line in status.splitlines() if line.startswith(("VmRSS:","VmHWM:"))}
    stat=Path(f"/proc/{p.pid}/stat").read_text().rsplit(")",1)[1].split()
    return {"rss_kib":values["VmRSS"],"peak_rss_kib":values["VmHWM"],
            "cpu_seconds":round((int(stat[11])+int(stat[12]))/os.sysconf("SC_CLK_TCK"),3)}

def recovery(n):
    require(type(n) is int and 1<=n<=8,"AGENT_LIMIT")
    started=time.monotonic()
    with tempfile.TemporaryDirectory(prefix="lab32-v19-") as tmp, Processes() as ps, contextlib.ExitStack() as stack:
        base=Path(tmp);root=base/"instance";tls=base/"tls";metrics=base/"metrics"
        metrics.mkdir(mode=0o700);setup(root);generate(tls);ca=tls/"ca.pem"
        api,url=ps.start_socket(API_CHILD,[root,tls],"https")
        exporter,metrics_url=ps.start_socket(EXPORT_CHILD,[metrics],"http")
        c=stack.enter_context(client(url,ca))
        m=stack.enter_context(httpx.Client(base_url=metrics_url,trust_env=False,timeout=3))
        def ready():
            try:return c.get("/ready").status_code==200 and c.get("/").status_code==200
            except httpx.HTTPError:return False
        wait_for(ready,15,"TLS_READY")
        try:
            with httpx.Client(base_url=url,trust_env=False,timeout=3) as bad:bad.get("/ready")
        except httpx.ConnectError:pass
        else:raise RuntimeError("UNTRUSTED_CA_ACCEPTED")
        def fresh(expected):
            try:
                r=m.get("/metrics")
                return r.status_code==200 and f"lab32_siem_snapshot_fresh {expected}" in r.text.splitlines()
            except httpx.HTTPError:return False
        wait_for(lambda:fresh(0),5,"EXPORTER_INITIAL")
        f=HttpFixture(stack,url,ca,credentials_path(root),"local-recovery",n)
        f.wave(1,"auth_burst")
        require(all(f.pending(t)==n for t in TENANTS) and f.indexed(0),"QUEUE_BEFORE_START")
        start=time.monotonic();worker=ps.worker(root,metrics)
        wait_for(lambda:f.indexed(4),30,"FIRST_DRAIN")
        first=round(time.monotonic()-start,3)
        wait_for(lambda:fresh(1),10,"FRESH_BEFORE_CRASH")
        pre=resources(worker)
        worker.kill();worker.wait(5)
        require(worker.returncode<0,"NOT_SIGNAL_KILLED")
        f.wave(2,"normal",replay=True)
        require(all(f.pending(t)==n for t in TENANTS) and f.indexed(4),"PENDING_AFTER_CRASH")
        # Real wall-clock expiry, exporter remains independent; do not edit timestamp.
        start=time.monotonic()
        wait_for(lambda:fresh(0),35,"STALE_AFTER_CRASH")
        stale=round(time.monotonic()-start,3)
        require(ready(),"API_DOWN_WITH_WORKER")
        start=time.monotonic();worker2=ps.worker(root,metrics)
        wait_for(lambda:f.indexed(7),30,"RECOVERY_DRAIN")
        tail=round(time.monotonic()-start,3)
        wait_for(lambda:fresh(1),10,"FRESH_AFTER_RESTART")
        evidence=f.check_evidence(7)
        usage={"api":resources(api),"exporter":resources(exporter),"worker_before_crash":pre,"worker_restarted":resources(worker2)}
        worker2.terminate();worker2.wait(5)
        db=Database(sqlite_path=root/"lab.db");keys=load_keyring(root/"keys.json")
        start=time.monotonic();archive=base/"fixture.enc";dest=base/"restored.db"
        b=backup(db,keys,archive)
        result=restore_candidate(archive,dest,ledger_export(db,keys),keys)
        restored=Database(sqlite_path=dest);svc=Service(restored,keys)
        with restored.tx() as tx:
            require(tx.one("SELECT status FROM system_state WHERE id=1")["status"]=="RESTORE_PENDING","RESTORE_GATE")
            require(tx.one("SELECT count(*) n FROM agent_credentials")["n"]==0,"RESTORE_AGENT_REVOKE")
            require(tx.one("SELECT count(*) n FROM assets WHERE enabled<>0")["n"]==0,"RESTORE_ASSETS")
            require(tx.one("SELECT count(*) n FROM sessions WHERE revoked=0")["n"]==0,"RESTORE_SESSIONS")
            count=0
            for t in TENANTS:
                rows=tx.all("SELECT * FROM siem_events WHERE tenant=?",(t,))
                for row in rows:validated_event(svc,t,row)
                count+=len(rows)
            require(count==evidence["indexed_rows"],"RESTORE_ROWS")
        require(result["state"]=="RESTORE_PENDING" and ready(),"RESTORE_SOURCE")
        return {"scope":"sqlite_real_child_processes_loopback_tls","tenants":2,"assets":n*2,"unique_batches":n*4,
                "replayed_batches":n*2,"worker_sigkill":True,"api_survived":True,"untrusted_ca_rejected":True,
                "snapshot_stale_observed":True,"stale_wait_seconds":stale,"first_drain_seconds":first,
                "recovery_drain_seconds":tail,**evidence,**f.latency(),"resources":usage,
                "backup_bytes":b["bytes"],"restore_verified_rows":count,"restore_quarantined":True,
                "restore_seconds":round(time.monotonic()-start,3),"elapsed_seconds":round(time.monotonic()-started,3)}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--authorized-disposable-linux-vm",action="store_true")
    p.add_argument("--agents-per-tenant",type=int,choices=range(1,9),default=4)
    a=p.parse_args()
    if os.getuid()==0 or not sys.platform.startswith("linux") or not a.authorized_disposable_linux_vm:p.error("VM Linux descartable propia, no root")
    try:print(json.dumps(recovery(a.agents_per_tenant),sort_keys=True));return 0
    except RuntimeError as exc:print("HOLD_LOCAL: "+str(exc));return 1
    except Exception:print("HOLD_LOCAL: error de ejecución; revisar contratos");return 1

if __name__=="__main__":raise SystemExit(main())
