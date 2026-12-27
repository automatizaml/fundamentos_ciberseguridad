"""Lectura incremental de archivos JSONL/Syslog propios; no acceso a /var/log ni sockets."""
import hashlib
import os
import stat
from contextlib import contextmanager
from .log_adapters import INPUTS,LINE_MAX,project,ParseError
from .agent_client import AgentError
from .siem_model import WireEvent,SourceReport

SCAN_LINES=128
SCAN_BYTES=131072
ANCHOR=256

@contextmanager
def private_dir(path):
    fd=os.open(path,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC)
    try:
        st=os.fstat(fd)
        if st.st_uid!=os.getuid() or st.st_mode&0o077:raise AgentError("PRIVATE_DIRECTORY_REQUIRED")
        yield fd
    finally:os.close(fd)

@contextmanager
def opened(dfd,name):
    try:fd=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC,dir_fd=dfd)
    except FileNotFoundError:
        yield None;return
    with os.fdopen(fd,"rb") as f:
        st=os.fstat(f.fileno())
        if not stat.S_ISREG(st.st_mode) or st.st_uid!=os.getuid() or st.st_mode&0o077 or st.st_nlink!=1:
            raise AgentError("PRIVATE_REGULAR_SOURCE_REQUIRED")
        yield f

def identity(f):
    st=os.fstat(f.fileno());return [st.st_dev,st.st_ino]
def anchor(f,offset):
    start=max(0,offset-ANCHOR)
    # Do not alter buffered read position.
    data=os.pread(f.fileno(),offset-start,start)
    if len(data)!=offset-start:raise AgentError("SOURCE_TRUNCATED")
    return hashlib.sha256(data).hexdigest()
def position(f,offset):
    return {"id":identity(f),"offset":offset,"anchor":anchor(f,offset)}
def check(f,cursor):
    if (identity(f)!=cursor["id"] or os.fstat(f.fileno()).st_size<cursor["offset"]
            or anchor(f,cursor["offset"])!=cursor["anchor"]):
        raise AgentError("SOURCE_REPLACED_OR_TRUNCATED")

def read_file(f,source,cursor,now,max_events):
    """Una página de registros completos, cursor tentativo y contadores sin valores privados."""
    if cursor is None:cursor=position(f,0)
    check(f,cursor);f.seek(cursor["offset"])
    events=[];seen=ignored=invalid=total=0
    offset=cursor["offset"];partial=False
    for _ in range(SCAN_LINES):
        if len(events)>=max_events or total>=SCAN_BYTES:break
        line=f.readline(LINE_MAX+1)
        if not line:break
        if len(line)>LINE_MAX:raise AgentError("SOURCE_LINE_TOO_LONG")
        if not line.endswith(b"\n"):partial=True;break  # incomplete write, do not advance
        if total+len(line)>SCAN_BYTES:break
        total+=len(line);offset+=len(line);seen+=1
        try:
            event=project(source,line,now)
            if event is None:ignored+=1
            else:events.append(event)
        except ParseError:invalid+=1
    # Detect modification of already-committed boundary during collection.
    check(f,cursor)
    if os.fstat(f.fileno()).st_size<offset:raise AgentError("SOURCE_TRUNCATED")
    nxt=position(f,offset)
    remaining=min(2_000_000_000,os.fstat(f.fileno()).st_size-offset)
    if remaining<0:raise AgentError("SOURCE_TRUNCATED")
    return events,nxt,{"seen":seen,"ignored":ignored,"invalid":invalid,"remaining_bytes":remaining,"state":"partial" if partial and remaining else "backlog" if remaining else "drained"}

def read_source(dfd,name,cursor,now,max_events):
    with opened(dfd,name) as current:
        if current is None:raise AgentError("SOURCE_MISSING")
        if cursor is None or identity(current)==cursor["id"]:
            return (*read_file(current,name,cursor,now,max_events),0)
        # Only coordinated rename/create with one closed previous file retained as .1.
        with opened(dfd,name+".1") as old:
            if old is None or identity(old)!=cursor["id"]:raise AgentError("SOURCE_REPLACED_OR_TRUNCATED")
            page,nxt,counts=read_file(old,name,cursor,now,max_events)
            size=os.fstat(old.fileno()).st_size
            if nxt["offset"]==size:
                # Producer must already have closed old writer. No guessing after copytruncate.
                check(old,nxt)
                remaining=min(2_000_000_000,os.fstat(current.fileno()).st_size)
                counts.update(remaining_bytes=remaining,state="backlog" if remaining else "drained")
                return page,position(current,0),counts,1
            if counts["seen"]==0:raise AgentError("ROTATED_SOURCE_INCOMPLETE")
            counts["remaining_bytes"]=min(2_000_000_000,counts["remaining_bytes"]+os.fstat(current.fileno()).st_size)
            return page,nxt,counts,0

def scan(dfd,sources,cursors,start,now,max_events=14):
    """Rotación round-robin. Renombrado coordinado .1 o HOLD sin avance si se pierde origen."""
    out=dict(cursors);events=[];report={"seen":0,"ignored":0,"invalid":0,"rotations":0};samples={}
    names={"journal.jsonl":"linux","syslog.log":"linux","nginx.jsonl":"nginx","postgres.jsonl":"postgres","docker.jsonl":"docker","application.jsonl":"application"}
    for i in range(len(sources)):
        idx=(start+i)%len(sources);name=sources[idx]
        page,nxt,counts,switched=read_source(dfd,name,cursors.get(name),now,max_events-len(events))
        out[name]=nxt;events+=page;report["rotations"]+=switched
        for k in ("seen","ignored","invalid"):report[k]+=counts[k]
        samples[name]=SourceReport(source=names[name],rotations=switched,**counts)
        if len(events)>=max_events:break
    if report["invalid"]:
        events.append(WireEvent(source="collector",code="collector_gap",count=min(100,report["invalid"]),observed_at=now))
    events.append(WireEvent(source="collector",code="collector_checkpoint",count=1,observed_at=now))
    # Checkpoint sólo significa que un proceso de lectura llegó a emitir; no significa cobertura.
    reports=[samples.get(name) or SourceReport(source=names[name],state="not_sampled",seen=0,ignored=0,invalid=0,remaining_bytes=None,rotations=0) for name in sources]
    return events,out,(start+1)%len(sources),report,reports
