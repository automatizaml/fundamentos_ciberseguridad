"""Ejemplo de instrumentación semántica local con lista cerrada de eventos."""
import argparse
import json
import os
import stat
from datetime import datetime,timezone
from .agent_client import AgentError
from .log_adapters import APP_CODES
from .log_reader import private_dir

def emit(directory,event,when=None):
    """Un registro por resultado observado por la aplicación; sin contexto libre."""
    if event not in APP_CODES:raise AgentError("APPLICATION_EVENT_INVALID")
    when=datetime.now(timezone.utc) if when is None else when
    if when.tzinfo is None:raise AgentError("APPLICATION_TIMESTAMP_INVALID")
    line=(json.dumps({"event":event,"timestamp":when.astimezone(timezone.utc).isoformat()},sort_keys=True)+"\n").encode()
    with private_dir(directory) as dfd:
        fd=os.open("application.jsonl",os.O_WRONLY|os.O_APPEND|os.O_CREAT|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC,0o600,dir_fd=dfd)
        try:
            st=os.fstat(fd)
            if not stat.S_ISREG(st.st_mode) or st.st_uid!=os.getuid() or st.st_mode&0o077 or st.st_nlink!=1:
                raise AgentError("PRIVATE_REGULAR_SOURCE_REQUIRED")
            if os.write(fd,line)!=len(line):raise AgentError("APPLICATION_PARTIAL_WRITE")
            os.fsync(fd)
        finally:os.close(fd)

def main():
    p=argparse.ArgumentParser(description="Emisor de práctica: declara resultados ficticios, no ejecuta intentos de acceso.")
    p.add_argument("directory");p.add_argument("event",choices=tuple(APP_CODES))
    a=p.parse_args()
    try:emit(a.directory,a.event)
    except (AgentError,OSError,ValueError):print("HOLD_APP_LOG");return 1
    print("APP_LOG_WRITTEN");return 0
if __name__=="__main__":raise SystemExit(main())
