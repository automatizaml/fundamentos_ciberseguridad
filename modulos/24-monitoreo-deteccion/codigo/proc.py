"""Lee sólo /proc/self/status y tiempos de su propio proceso."""
from pathlib import Path
import time,os
def parse(s):
    out={}
    for line in s.splitlines():
        k,_,v=line.partition(":")
        if k in ("VmRSS","Threads"):
            parts=v.split()
            if k=="VmRSS":
                if len(parts)!=2 or parts[1]!="kB":raise ValueError("unidad")
                out["rss_bytes"]=int(parts[0])*1024
            else:out["threads"]=int(parts[0])
    return out
def demo():
    d=parse(Path("/proc/self/status").read_text());t=time.monotonic_ns();p=time.process_time_ns()
    sum(i*i for i in range(1000))
    return {"rss_positive":d.get("rss_bytes",0)>0,"threads_positive":d.get("threads",0)>0,
            "monotonic_nonnegative":time.monotonic_ns()>=t,"cpu_nonnegative":time.process_time_ns()>=p}
if __name__=="__main__":print(demo())
