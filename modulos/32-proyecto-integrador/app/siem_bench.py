"""Microbenchmark acotado del pipeline SQLite, exclusivamente datos sintéticos y DB temporal."""
import argparse
import json
import tempfile
import time
from pathlib import Path
from .assets import Assets
from .crypto import new_keyring
from .db import Database,init_sqlite
from .service import Service,seed
from .siem import Siem
from .siem_model import scenario
from .siem_worker import cycle

def benchmark(batches=32):
    if type(batches) is not int or not 1<=batches<=64:raise ValueError("1..64 por tenant")
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/"bench.db";init_sqlite(path);db=Database(sqlite_path=path)
        users=seed(db);now=[1800000000]
        svc=Service(db,new_keyring(),clock=lambda:now[0])
        siem=Siem(svc);agents=[]
        for t in ("lab-a","lab-b"):
            u=next(x for x in users if x["login"]==t+"-manager")
            access=svc.login(u["login"],u["password"])["access_token"]
            agents.append(Assets(svc).create(access,"bench-fixture")["agent_token"])
        start=time.perf_counter()
        for seq in range(1,batches+1):
            for agent in agents:siem.ingest(agent,scenario(seq,now[0],"normal"))
            now[0]+=5
        ingest=time.perf_counter()-start
        start=time.perf_counter();processed=rounds=0
        for _ in range(1+(batches+7)//8):
            report=cycle(svc);rounds+=1;processed+=report["events"]
            with db.tx() as c:
                pending=c.one("SELECT count(*) n FROM siem_queue WHERE state='pending'")["n"]
            if pending==0:break
            now[0]+=2
        duration=time.perf_counter()-start
        with db.tx() as c:retained=c.one("SELECT count(*) n FROM siem_events")["n"]
        expected=batches*2*3
        if pending or processed!=expected or retained!=expected:raise RuntimeError("benchmark oracle mismatch")
        return {"tenants":2,"batches":2*batches,"expected_rows":expected,"indexed_rows":retained,"pending":pending,"rounds":rounds,
                "ingest_seconds":round(ingest,4),"index_seconds":round(duration,4),
                "index_rows_per_second":round(processed/max(duration,1e-9),1),
                "scope":"synthetic_sqlite_in_process_no_tls_no_sleep"}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--batches-per-tenant",type=int,default=32,choices=range(1,65))
    a=p.parse_args();print(json.dumps(benchmark(a.batches_per_tenant),sort_keys=True))
if __name__=="__main__":main()
