"""Snapshot privado del worker y exporter independiente de sólo lectura, loopback fijo."""
import argparse
import fcntl
import json
import os
import stat
import time
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler,HTTPServer
from pathlib import Path

from .agent_client import AgentError,private_read,persist
from .log_reader import private_dir

STATES=("ok","failed","not_due","clock","busy")
COUNTERS=STATES+("events","opened")
FRESH=30
MAX_INT=2**63-1
FILE="siem-metrics.json"
LOCK="siem-metrics.lock"

def integer(x,maximum=MAX_INT):
    return type(x) is int and 0<=x<=maximum

def checked(result):
    if not isinstance(result,dict) or set(result)!=set(COUNTERS) or any(not integer(v) for v in result.values()):
        raise ValueError("invalid worker counters")
    return dict(result)

class Snapshot:
    def __init__(self,path,clock=time.time):
        self.path=path;self.clock=clock;self.rounds=0;self.totals={k:0 for k in COUNTERS}
    def record(self,result):
        counts=checked(result);stamp=int(self.clock())
        totals={k:self.totals[k]+counts[k] for k in COUNTERS}
        if not integer(stamp) or not integer(self.rounds+1) or any(not integer(v) for v in totals.values()):
            raise ValueError("invalid snapshot clock or counter")
        snapshot={"version":1,"stamp":stamp,"rounds":self.rounds+1,"totals":totals}
        persist(self.path,snapshot)
        self.rounds+=1;self.totals=totals
    @classmethod
    @contextmanager
    def open(cls,directory):
        if directory is None:
            yield None;return
        with private_dir(directory) as fd:
            lock=os.open(LOCK,os.O_RDWR|os.O_CREAT|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC,0o600,dir_fd=fd)
            try:
                st=os.fstat(lock)
                if not stat.S_ISREG(st.st_mode) or st.st_nlink!=1 or st.st_uid!=os.getuid() or st.st_mode&0o077:
                    raise ValueError("private metrics lock required")
                fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
                yield cls(Path(f"/proc/self/fd/{fd}")/FILE)
            finally:os.close(lock)

def load(path):
    obj=json.loads(private_read(path,4096))
    if not isinstance(obj,dict) or set(obj)!={"version","stamp","rounds","totals"} or type(obj["version"]) is not int or obj["version"]!=1 or not integer(obj["stamp"]) or not integer(obj["rounds"]) or obj["rounds"]==0:
        raise ValueError("invalid metrics snapshot")
    checked(obj["totals"])
    return obj

def render(path,now=None):
    now=int(time.time()) if now is None else now
    try:
        o=load(path);age=now-o["stamp"]
    except (ValueError,TypeError,OSError,AgentError):
        return "# TYPE lab32_siem_snapshot_valid gauge\nlab32_siem_snapshot_valid 0\n# TYPE lab32_siem_snapshot_fresh gauge\nlab32_siem_snapshot_fresh 0\n"
    out=["# TYPE lab32_siem_snapshot_valid gauge","lab32_siem_snapshot_valid 1",
         "# TYPE lab32_siem_snapshot_fresh gauge",f"lab32_siem_snapshot_fresh {int(0<=age<=FRESH)}",
         "# TYPE lab32_siem_snapshot_timestamp_seconds gauge",f"lab32_siem_snapshot_timestamp_seconds {o['stamp']}",
         "# TYPE lab32_siem_snapshot_age_seconds gauge",f"lab32_siem_snapshot_age_seconds {age}",
         "# TYPE lab32_siem_worker_rounds_total counter",f"lab32_siem_worker_rounds_total {o['rounds']}",
         "# TYPE lab32_siem_worker_results_total counter"]
    out.extend(f'lab32_siem_worker_results_total{{result="{k}"}} {o["totals"][k]}' for k in STATES)
    out.extend(["# TYPE lab32_siem_worker_events_total counter",f"lab32_siem_worker_events_total {o['totals']['events']}",
                "# TYPE lab32_siem_worker_cases_opened_total counter",f"lab32_siem_worker_cases_opened_total {o['totals']['opened']}"])
    return "\n".join(out)+"\n"

def handler(path,clock=time.time):
    class MetricsHandler(BaseHTTPRequestHandler):
        def log_message(self,*_):pass
        def setup(self):
            self.request.settimeout(2);super().setup()
        def do_GET(self):
            if self.path!="/metrics":
                self.send_error(404);return
            result=render(path,int(clock())).encode()
            self.send_response(200);self.send_header("Content-Type","text/plain; version=0.0.4; charset=utf-8")
            self.send_header("Cache-Control","no-store");self.send_header("Content-Length",str(len(result)));self.end_headers()
            self.wfile.write(result)
    return MetricsHandler

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dir",type=Path,required=True)
    p.add_argument("--port",type=int,choices=range(9464,9472),default=9464)
    p.add_argument("--authorized-isolated-linux-vm",action="store_true")
    p.add_argument("--compose-isolated",action="store_true",help="internal network only; never publish exporter port")
    a=p.parse_args()
    if os.getuid()==0 or not a.authorized_isolated_linux_vm:p.error("VM aislada propia no root")
    if a.compose_isolated and os.environ.get("LAB32_PRIVATE_COMPOSE")!="1":p.error("explicit internal Compose profile required")
    bind="0.0.0.0" if a.compose_isolated else "127.0.0.1"
    try:
        with private_dir(a.dir) as fd, HTTPServer((bind,a.port),handler(Path(f"/proc/self/fd/{fd}")/FILE)) as server:
            server.serve_forever()
    except KeyboardInterrupt:return 0
    except (ValueError,OSError,AgentError):
        print("HOLD_METRICS_EXPORTER: revisar directorio y puerto local");return 1
    return 0

if __name__=="__main__":raise SystemExit(main())
