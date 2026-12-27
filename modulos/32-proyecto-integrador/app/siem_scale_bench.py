"""Escalones reproducibles SQLite, exclusivamente fixtures temporales. No mide PG."""
import argparse
import json
import math
import statistics
import tempfile
import time
from pathlib import Path
from .assets import Assets
from .crypto import new_keyring
from .db import Database,init_sqlite
from .service import Service,new_id
from .siem import Siem,validated_event
from .siem_model import scenario
from .siem_worker import cycle

def quantile(values,p):
    if not values or not 0<p<=1:raise ValueError("quantile")
    return sorted(values)[math.ceil(p*len(values))-1]

def measure(tenants,batches):
    if type(tenants) is not int or not 1<=tenants<=16 or type(batches) is not int or not 1<=batches<=128:
        raise ValueError("fixture limit")
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/"scale.db";init_sqlite(path);db=Database(sqlite_path=path)
        now=[1800000000];s=Service(db,new_keyring(),clock=lambda:now[0]);siem=Siem(s);agents=[]
        # Direct fixture enrolment only, not an alternative production auth flow.
        with db.tx(True) as c:
            for i in range(tenants):
                t=f"fixture-{i:02d}";aid=new_id()
                c.execute("INSERT INTO tenants VALUES(?)",(t,))
                c.execute("INSERT INTO assets(tenant,id,label,enabled,revision,created) VALUES(?,?,?,1,1,?)",(t,aid,"scale-fixture",now[0]))
                agent,_=Assets(s).issue(c,t,aid);agents.append(agent)
        start=time.perf_counter()
        for seq in range(1,batches+1):
            for agent in agents:siem.ingest(agent,scenario(seq,now[0],"normal"))
            now[0]+=5
        ingest=time.perf_counter()-start
        round_times=[];processed=0;pending=None;start=time.perf_counter()
        for _ in range(2+(batches+7)//8):
            begin=time.perf_counter()
            report=cycle(s);round_times.append(time.perf_counter()-begin)
            if report["failed"] or report["clock"]:raise RuntimeError("worker failed")
            processed+=report["events"]
            with db.tx() as c:pending=c.one("SELECT count(*) n FROM siem_queue")["n"]
            if pending==0:break
            now[0]+=2
        elapsed=time.perf_counter()-start
        with db.tx() as c:
            rows=c.all("SELECT tenant,count(*) n FROM siem_events GROUP BY tenant ORDER BY tenant")
            if len(rows)!=tenants or any(r["n"]!=batches*3 for r in rows):raise RuntimeError("tenant oracle")
            for r in c.all("SELECT * FROM siem_events"):validated_event(s,r["tenant"],r)
        expected=tenants*batches*3
        if pending or processed!=expected:raise RuntimeError("pipeline oracle")
        return {"tenants":tenants,"batches":tenants*batches,"rows":expected,"pending":pending,"rounds":len(round_times),
                "ingest_s":round(ingest,4),"drain_s":round(elapsed,4),"rows_per_drain_s":round(expected/max(elapsed,1e-9),1),
                "round_p50_ms":round(statistics.median(round_times)*1000,2),"round_p95_ms":round(quantile(round_times,.95)*1000,2)}

def suite(repeats=3):
    if type(repeats) is not int or not 1<=repeats<=5:raise ValueError("repeat limit")
    return {"scope":"sqlite_synthetic_direct_service_clock_fixture_no_tls_no_sleep","levels":[
        {"tenants":t,"batches_per_tenant":b,"runs":[measure(t,b) for _ in range(repeats)]}
        for t,b in ((2,16),(4,64),(16,128))]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repeats",type=int,choices=range(1,6),default=3)
    a=p.parse_args();print(json.dumps(suite(a.repeats),sort_keys=True))
if __name__=="__main__":main()
