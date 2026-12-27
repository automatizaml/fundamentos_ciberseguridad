"""Colector de sólo lectura; no recopila logs, identidad, IP ni secretos."""
import os
import math
import subprocess
from datetime import datetime,timezone
from pathlib import Path
from .telemetry import Telemetry

def sample(sequence,now,**values):
    return Telemetry(schema_version=1,sequence=sequence,observed_at=now,**values)

def synthetic(sequence,now):
    return sample(sequence,now,mode="synthetic",uptime_seconds=3600,
        cpu_count=2,load_per_cpu_pct=35,memory_used_pct=61,
        disk_used_pct=88 if sequence%3==0 else 42,
        ssh_password_auth="disabled",cert_days_remaining=45,
        services={"ssh":"active","nginx":"active","postgres":"active","docker":"unknown"})

def cap_read(path,limit):
    with Path(path).open("rb") as f:
        value=f.read(limit+1)
    if len(value)>limit: raise ValueError("size")
    return value

def bounded(fn,lo,hi):
    try:
        v=fn()
        if not math.isfinite(v) or not lo<=v<=hi: return None
        return int(v)
    except (OSError,ValueError,KeyError,IndexError,ZeroDivisionError,OverflowError):
        return None

def memory_pct(text):
    parts={}
    for line in text.splitlines():
        fields=line.split()
        if len(fields)==3 and fields[2]=="kB": parts[fields[0]]=int(fields[1])
    return 100*(1-parts["MemAvailable:"]/parts["MemTotal:"])

def static_ssh(text):
    values=[]
    for line in text.splitlines():
        f=line.split("#",1)[0].split()
        if not f: continue
        key=f[0].lower()
        if key in ("include","match"): return "unknown"
        if key=="passwordauthentication":
            if len(f)!=2: return "unknown"
            values.append(f[1].lower())
    return {"yes":"enabled","no":"disabled"}.get(values[0],"unknown") if len(values)==1 else "unknown"

def service(unit):
    try:
        result=subprocess.run(["/usr/bin/systemctl","is-active","--quiet",unit],
           stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=2,check=False)
        return {0:"active",3:"not_active"}.get(result.returncode,"unknown")
    except (OSError,subprocess.TimeoutExpired): return "unknown"

def cert_days(path,now):
    from cryptography import x509
    cert=x509.load_pem_x509_certificate(cap_read(path,65536))
    seconds=(cert.not_valid_after_utc-datetime.fromtimestamp(now,timezone.utc)).total_seconds()
    return math.floor(seconds/86400)

def local_vm(sequence,now,public_cert=None):
    import sys
    if sys.platform!="linux" or os.geteuid()==0: raise ValueError("Linux VM non-root required")
    cpu=bounded(lambda:os.cpu_count() or 0,1,4096)
    try: ssh=static_ssh(cap_read("/etc/ssh/sshd_config",16384).decode("utf-8"))
    except (OSError,ValueError,UnicodeError): ssh="unknown"
    def disk():
        st=os.statvfs("/"); used=st.f_blocks-st.f_bfree
        return 100*used/(used+st.f_bavail)
    return sample(sequence,now,mode="local_vm",
        uptime_seconds=bounded(lambda:float(cap_read("/proc/uptime",1024).split()[0]),0,315360000),
        cpu_count=cpu,load_per_cpu_pct=bounded(lambda:100*os.getloadavg()[0]/(cpu or 0),0,10000),
        memory_used_pct=bounded(lambda:memory_pct(cap_read("/proc/meminfo",16384).decode()),0,100),
        disk_used_pct=bounded(disk,0,100),ssh_password_auth=ssh,
        cert_days_remaining=bounded(lambda:cert_days(public_cert,now),-3650,3650) if public_cert else None,
        services={key:service(unit) for key,unit in (("ssh","ssh.service"),("nginx","nginx.service"),("postgres","postgresql.service"),("docker","docker.service"))})
