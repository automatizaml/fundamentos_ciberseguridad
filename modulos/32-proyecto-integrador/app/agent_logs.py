"""SIEM v1.6: lector incremental de exportaciones explícitas propias, HTTPS loopback."""
import argparse
import fcntl
import hashlib
import json
import os
import random
import signal
import threading
import re
import ssl
import stat
import time
from pathlib import Path
import httpx
from .agent_client import AgentError,private_read,persist
from .assets import AGENT_PATTERN
from .log_adapters import INPUTS
from .log_reader import private_dir,scan
from .siem_model import BatchV2,parse_batch

VERSION=1
MAX_STATE=32768

def valid_int(x,maximum=2**63-1):
    return type(x) is int and 0<=x<=maximum

def valid_cursors(cur,sources):
    if not isinstance(cur,dict) or not set(cur)<=set(sources):return False
    for v in cur.values():
        if (not isinstance(v,dict) or set(v)!={"id","offset","anchor"} or not isinstance(v["id"],list)
            or len(v["id"])!=2 or not all(valid_int(i,2**64-1) for i in v["id"])
            or not valid_int(v["offset"]) or not isinstance(v["anchor"],str)
            or not re.fullmatch(r"[a-f0-9]{64}",v["anchor"])):return False
    return True

def load(path,token,sources,root_id):
    fingerprint=hashlib.sha256((token+"\0local-logs").encode()).hexdigest()
    empty={"version":VERSION,"stream":"local_logs","fingerprint":fingerprint,"sources":list(sources),
           "root_id":root_id,"last_ack":0,"cursors":{},"turn":0,"pending":None}
    try:state=json.loads(private_read(path,MAX_STATE))
    except FileNotFoundError:return empty
    except (ValueError,UnicodeError):raise AgentError("STATE_INVALID") from None
    if not isinstance(state,dict) or set(state)!=set(empty):raise AgentError("STATE_INVALID")
    for k in ("version","stream","fingerprint","sources","root_id"):
        if state[k]!=empty[k]:raise AgentError("STATE_BINDING_MISMATCH")
    if not valid_int(state["last_ack"],2_000_000_000) or not valid_int(state["turn"],len(sources)-1) or not valid_cursors(state["cursors"],sources):
        raise AgentError("STATE_INVALID")
    p=state["pending"]
    if p is not None:
        try:
            if not isinstance(p,dict) or set(p)!={"body","cursors","turn","report"}:raise ValueError()
            body=parse_batch(p["body"])
            if body.mode!="local_vm" or body.sequence!=state["last_ack"]+1:raise ValueError()
            if not valid_cursors(p["cursors"],sources) or not valid_int(p["turn"],len(sources)-1):raise ValueError()
            if not isinstance(p["report"],dict) or set(p["report"])!={"seen","ignored","invalid","rotations"} or not all(valid_int(v,1000) for v in p["report"].values()):raise ValueError()
        except (ValueError,TypeError):raise AgentError("STATE_INVALID") from None
    return state

def run(client,token,state_dir,input_dir,sources,clock=time.time):
    """Persiste cuerpo + cursores candidatos antes de POST. Confirma ambos sólo después de ACK."""
    sources=tuple(sources)
    if not sources or len(set(sources))!=len(sources) or any(x not in INPUTS for x in sources) or {"journal.jsonl","syslog.log"}<=set(sources):
        raise AgentError("SOURCE_CONFIGURATION")
    if not AGENT_PATTERN.fullmatch(token):raise AgentError("TOKEN_FORMAT")
    state_dir=Path(state_dir).absolute();input_dir=Path(input_dir).absolute()
    with private_dir(state_dir) as sfd,private_dir(input_dir) as dfd:
        a,b=os.fstat(sfd),os.fstat(dfd)
        if (a.st_dev,a.st_ino)==(b.st_dev,b.st_ino):raise AgentError("SEPARATE_DIRECTORIES_REQUIRED")
        root_id=[b.st_dev,b.st_ino]
        # Anchor atomic persistence to the validated directory; Linux /proc fd.
        path=Path(f"/proc/self/fd/{sfd}")/"local-logs.json"
        lock=os.open("local-logs.lock",os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC,0o600,dir_fd=sfd)
        try:
            st=os.fstat(lock)
            if not stat.S_ISREG(st.st_mode) or st.st_uid!=os.getuid() or st.st_mode&0o077 or st.st_nlink!=1:raise AgentError("LOCK_INVALID")
            try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:raise AgentError("AGENT_BUSY") from None
            state=load(path,token,sources,root_id)
            if state["pending"] is None:
                now=int(clock())
                events,cursors,turn,report,reports=scan(dfd,sources,state["cursors"],state["turn"],now)
                body=BatchV2(schema_version=2,sequence=state["last_ack"]+1,mode="local_vm",events=events,reports=reports)
                state["pending"]={"body":body.model_dump(mode="json"),"cursors":cursors,"turn":turn,"report":report}
                persist(path,state)
            p=state["pending"];body=p["body"];payload=json.dumps(body,sort_keys=True,separators=(",",":")).encode()
            try:r=client.post("/agent/v1/events",headers={"Authorization":"Agent "+token,"Content-Type":"application/json"},content=payload)
            except httpx.HTTPError:raise AgentError("TRANSPORT_FAILURE") from None
            if r.status_code!=200:raise AgentError("HTTP_"+str(r.status_code))
            try:ack=r.json()
            except ValueError:raise AgentError("ACK_INVALID") from None
            if (not isinstance(ack,dict) or set(ack)!={"sequence","duplicate","received"} or type(ack["sequence"]) is not int
                or ack["sequence"]!=body["sequence"] or type(ack["duplicate"]) is not bool or not valid_int(ack["received"])):
                raise AgentError("ACK_INVALID")
            state.update(last_ack=ack["sequence"],cursors=p["cursors"],turn=p["turn"],pending=None)
            persist(path,state)
            return {"sequence":ack["sequence"],"duplicate":ack["duplicate"],"records":len(body["events"]),**p["report"]}
        finally:os.close(lock)

TRANSIENT={"TRANSPORT_FAILURE","HTTP_429","HTTP_500","HTTP_502","HTTP_503","HTTP_504","AGENT_BUSY"}
def loop(send,stop,emit,*,continuous=False,jitter=random.uniform,interval=5.5):
    """Sólo reintenta fallos transitorios; estado/outbox los preserva run. Nunca duerme con lock."""
    if interval<5:raise ValueError("interval")
    streak=0
    while not stop.is_set():
        try:
            result=send()
        except AgentError as exc:
            code=str(exc)
            if not continuous or code not in TRANSIENT:raise
            streak=min(streak+1,10)
            delay=min(60.0,5.5*2**min(streak-1,4)+jitter(0,1))
            emit({"state":"retry","reason":code,"delay_seconds":round(delay,2)})
            stop.wait(delay)
            continue
        streak=0;emit(result)
        if not continuous:break
        stop.wait(interval)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--authorized-isolated-linux-vm",action="store_true")
    p.add_argument("--input-dir",type=Path,required=True)
    p.add_argument("--state-dir",type=Path,required=True)
    p.add_argument("--source",choices=INPUTS,action="append",required=True)
    p.add_argument("--token-file",type=Path,required=True)
    p.add_argument("--ca",type=Path,required=True)
    p.add_argument("--edge",action="store_true")
    p.add_argument("--continuous",action="store_true",help="bucle con backoff; señal SIGINT/SIGTERM detiene después del intento actual")
    a=p.parse_args()
    if os.getuid()==0 or not a.authorized_isolated_linux_vm:p.error("requiere usuario sin privilegios y VM aislada propia autorizada")
    stop=threading.Event()
    for sig in (signal.SIGINT,signal.SIGTERM):signal.signal(sig,lambda *_:stop.set())
    try:
        token=private_read(a.token_file,128).decode("ascii").strip()
        ca=ssl.create_default_context(cafile=str(a.ca))
        with httpx.Client(base_url="https://127.0.0.1:"+("8443" if a.edge else "9443"),verify=ca,
                          trust_env=False,follow_redirects=False,timeout=8) as client:
            loop(lambda:run(client,token,a.state_dir,a.input_dir,a.source),stop,lambda x:print(json.dumps(x,sort_keys=True),flush=True),continuous=a.continuous)
        return 0
    except AgentError as e:print("HOLD_LOG_COLLECTOR:",str(e));return 1
    except (ValueError,OSError):print("HOLD_LOG_COLLECTOR: LOCAL_CONFIGURATION");return 1
if __name__=="__main__":raise SystemExit(main())
