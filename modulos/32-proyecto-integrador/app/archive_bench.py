"""Benchmark aislado del almacenamiento histórico, no ingestión SIEM ni red.

Genera tags de prueba con el mismo formato de evento, sin escribir en hot DB.
Perfiles cerrados: 2.000, 100.000, 1.000.000 de filas repartidas en dos tenants.
"""
import argparse
import json
import resource
import secrets
import tempfile
import time
import uuid
from pathlib import Path
from types import SimpleNamespace
from .archive_tiers import Archive,build,require,TENANTS
from .siem import proof,event_material
from .siem_model import CATALOG

PROFILES={"smoke":1000,"medium":50_000,"million":500_000}
CODES=("linux_auth_failure","nginx_http_4xx","postgres_connection_error","application_auth_success","docker_service_started","collector_checkpoint")

def synthetic_rows(t,n,audit):
    s=SimpleNamespace(keys={"audit":audit})
    ids=[(str(uuid.uuid5(uuid.NAMESPACE_URL,t+"/asset/"+str(i))),str(uuid.uuid5(uuid.NAMESPACE_URL,t+"/generation/"+str(i)))) for i in range(24)]
    for i in range(1,n+1):
        code=CODES[(i-1)%len(CODES)];source,category,severity=CATALOG[code]
        asset,generation=ids[(i-1)%len(ids)];stamp=1_800_000_000+i//100
        r={"tenant":t,"event_no":i,"asset":asset,"generation":generation,"batch_seq":1+(i-1)//24,
           "offset_no":1,"source":source,"code":code,"category":category,"severity":severity,
           "count":1,"observed":stamp,"received":stamp+1,"processed":stamp+2,"mode":"synthetic"}
        r["tag"]=proof(s,t,"event",event_material(r));yield r

def run(profile):
    n=PROFILES[profile];audit=secrets.token_hex(32);key=secrets.token_hex(32)
    started=time.perf_counter();timings={"build_seconds":0.0,"verify_seconds":0.0,"query_seconds":0.0,"cold_seconds":0.0}
    totals={"verified_rows":0,"segments":0,"raw_segment_bytes":0,"encrypted_segment_bytes":0,"manifest_bytes":0}
    cold_rows=0;queries=0;max_segments=0
    with tempfile.TemporaryDirectory(prefix="lab32-archive-fixture-") as parent:
        root=Path(parent)
        for tenant in TENANTS:
            p=root/(tenant+"-warm")
            start=time.perf_counter();anchor=build(p,tenant,"synthetic_storage",synthetic_rows(tenant,n,audit),audit,key,n,n)
            timings["build_seconds"]+=time.perf_counter()-start
            a=Archive(p,anchor,tenant,audit,key);start=time.perf_counter();v=a.verify()
            timings["verify_seconds"]+=time.perf_counter()-start;require(v["verified_rows"]==n,"VERIFY")
            for k in totals:totals[k]+=v[k]
            start=time.perf_counter()
            for i in (1, max(1,n//2-2), max(1,n-49)):
                result=a.search(i,min(i+49,n));require([r["event_no"] for r in result["events"]]==list(range(i,min(i+49,n)+1)),"QUERY")
                max_segments=max(max_segments,result["segments_read"]);queries+=1
            timings["query_seconds"]+=time.perf_counter()-start
            # Million-profile scrubs every warmed event. Copy in smoke/medium to
            # bound extra I/O; actual cold copy measured for 100k rows.
            if profile!="million":
                start=time.perf_counter();cold=a.cold_copy(root/(tenant+"-cold"))
                timings["cold_seconds"]+=time.perf_counter()-start;cold_rows+=cold["verified_rows"]
    require(totals["verified_rows"]==2*n,"COUNT")
    return {"scope":"offline_synthetic_archive_not_siem_ingestion","profile":profile,"tenants":2,
            **totals,**{k:round(v,4) for k,v in timings.items()},"queries":queries,"query_max_segments":max_segments,
            "cold_verified_rows":cold_rows,"elapsed_seconds":round(time.perf_counter()-started,4),
            "build_rows_per_s":round(2*n/timings["build_seconds"],2),"verify_rows_per_s":round(2*n/timings["verify_seconds"],2),
            "segment_compression_ratio":round(totals["raw_segment_bytes"]/totals["encrypted_segment_bytes"],3),
            "peak_rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}

def main():
    import os,sys
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--profile",choices=PROFILES,default="smoke")
    p.add_argument("--authorized-disposable-linux-vm",action="store_true");a=p.parse_args()
    if not a.authorized_disposable_linux_vm or not sys.platform.startswith("linux") or os.getuid()==0:
        p.error("requires authorized disposable Linux nonroot fixture")
    try:print(json.dumps(run(a.profile),sort_keys=True));return 0
    except Exception as exc:print("HOLD_ARCHIVE: "+type(exc).__name__);return 1
if __name__=="__main__":raise SystemExit(main())
