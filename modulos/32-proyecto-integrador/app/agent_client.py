"""Emisor de laboratorio. No controla el host ni acepta órdenes del servidor."""
import argparse
import fcntl
import hashlib
import json
import os
import ssl
import stat
import tempfile
import time
from pathlib import Path
import httpx
from .assets import AGENT_PATTERN
from .telemetry import Telemetry
from .agent_collect import synthetic,local_vm

class AgentError(Exception): pass

def private_read(path,limit):
    fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
    with os.fdopen(fd,"rb") as f:
        st=os.fstat(f.fileno())
        if not stat.S_ISREG(st.st_mode) or st.st_mode&0o077 or st.st_uid!=os.getuid():
            raise AgentError("PRIVATE_FILE_REQUIRED")
        value=f.read(limit+1)
    if len(value)>limit: raise AgentError("FILE_TOO_LARGE")
    return value

def persist(path,state):
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        name=f.name
        try:
            f.write(json.dumps(state,separators=(",",":"),sort_keys=True).encode())
            f.flush();os.fsync(f.fileno())
            os.replace(name,path)
            dfd=os.open(path.parent,os.O_RDONLY|os.O_DIRECTORY)
            try: os.fsync(dfd)
            finally: os.close(dfd)
        finally:
            if os.path.exists(name): os.unlink(name)

def load_state(path,token,model=Telemetry):
    fingerprint=hashlib.sha256(token.encode() if model is Telemetry else (token+"\0events").encode()).hexdigest()
    empty={"credential_fingerprint":fingerprint,"last_ack":0,"pending":None}
    if model is not Telemetry:empty["stream"]="events"
    try: state=json.loads(private_read(path,8192))
    except FileNotFoundError: return empty
    except (ValueError,UnicodeError): raise AgentError("STATE_INVALID") from None
    if not isinstance(state,dict) or set(state)!=set(empty) or not isinstance(state["credential_fingerprint"],str) or type(state["last_ack"]) is not int or not 0<=state["last_ack"]<=2_000_000_000:
        raise AgentError("STATE_INVALID")
    if model is not Telemetry and state.get("stream")!="events":raise AgentError("STATE_INVALID")
    if state["pending"] is not None:
        try: body=model.model_validate(state["pending"])
        except ValueError: raise AgentError("STATE_INVALID") from None
        if body.sequence!=state["last_ack"]+1: raise AgentError("STATE_INVALID")
    if state["credential_fingerprint"]!=fingerprint: return empty
    return state

def run_once(client,token,path,collect=synthetic,clock=time.time,*,model=Telemetry):
    from .siem_model import Batch
    if model not in (Telemetry,Batch):raise AgentError("INVALID_STREAM")
    endpoint="/agent/v1/heartbeat" if model is Telemetry else "/agent/v1/events"
    path=Path(path)
    if not AGENT_PATTERN.fullmatch(token): raise AgentError("TOKEN_FORMAT")
    if path.parent.stat().st_mode&0o077 or path.parent.stat().st_uid!=os.getuid(): raise AgentError("PRIVATE_DIRECTORY_REQUIRED")
    lock=os.open(str(path)+".lock",os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW,0o600)
    try:
        if not stat.S_ISREG(os.fstat(lock).st_mode): raise AgentError("LOCK_INVALID")
        try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError: raise AgentError("AGENT_BUSY") from None
        state=load_state(path,token,model)
        if state["pending"] is None:
            state["pending"]=model.model_validate(collect(state["last_ack"]+1,int(clock())).model_dump(mode="json")).model_dump(mode="json")
            persist(path,state)
        pending=state["pending"]
        try:
            r=client.post(endpoint,headers={"Authorization":"Agent "+token,"Content-Type":"application/json"},content=json.dumps(pending,sort_keys=True,separators=(",",":")).encode())
        except httpx.HTTPError: raise AgentError("TRANSPORT_FAILURE") from None
        if r.status_code!=200: raise AgentError("HTTP_"+str(r.status_code))
        try: ack=r.json()
        except ValueError: raise AgentError("ACK_INVALID") from None
        if not isinstance(ack,dict) or set(ack)!={"sequence","duplicate","received"} or type(ack["sequence"]) is not int or ack["sequence"]!=pending["sequence"] or type(ack["duplicate"]) is not bool or type(ack["received"]) is not int:
            raise AgentError("ACK_INVALID")
        state["last_ack"]=ack["sequence"];state["pending"]=None;persist(path,state)
        return ack
    finally: os.close(lock)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--token-file",type=Path,required=True)
    p.add_argument("--state",type=Path,required=True)
    p.add_argument("--ca",type=Path,required=True)
    p.add_argument("--edge",action="store_true",help="proxy local 8443 en vez de 9443")
    p.add_argument("--mode",choices=("synthetic","local_vm"),default="synthetic")
    p.add_argument("--authorized-isolated-linux-vm",action="store_true")
    p.add_argument("--certificate",type=Path,help="sólo certificado X.509 público del laboratorio")
    a=p.parse_args()
    if a.mode=="local_vm" and not a.authorized_isolated_linux_vm: p.error("requiere VM aislada autorizada, no root")
    if a.certificate and a.mode!="local_vm": p.error("certificado sólo para local_vm")
    try:
        token=private_read(a.token_file,128).decode("ascii").strip()
        context=ssl.create_default_context(cafile=str(a.ca))
        collect=synthetic if a.mode=="synthetic" else lambda seq,now:local_vm(seq,now,a.certificate)
        with httpx.Client(base_url="https://127.0.0.1:"+("8443" if a.edge else "9443"),verify=context,
            trust_env=False,follow_redirects=False,timeout=8) as client:
            ack=run_once(client,token,a.state,collect)
        print("ACK",ack["sequence"],"duplicate="+str(ack["duplicate"]))
    except AgentError as e:
        print("HOLD_AGENT:",str(e));return 1
    except (OSError,ValueError):
        print("HOLD_AGENT: LOCAL_CONFIGURATION");return 1
    return 0
if __name__=="__main__": raise SystemExit(main())
