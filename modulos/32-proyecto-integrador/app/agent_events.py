"""Emisor de eventos sintéticos SIEM únicamente en HTTPS loopback; no lee logs del host."""
import argparse
import ssl
from pathlib import Path
import httpx
from .agent_client import private_read,run_once,AgentError
from .siem_model import Batch,scenario

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--token-file",type=Path,required=True)
    p.add_argument("--state",type=Path,required=True,help="archivo exclusivo de secuencia SIEM; no usar state.json de heartbeat")
    p.add_argument("--ca",type=Path,required=True)
    p.add_argument("--edge",action="store_true")
    p.add_argument("--scenario",choices=("normal","auth_burst","http_errors","change_service","checkpoint"),default="normal")
    a=p.parse_args()
    try:
        token=private_read(a.token_file,128).decode("ascii").strip()
        context=ssl.create_default_context(cafile=str(a.ca))
        with httpx.Client(base_url="https://127.0.0.1:"+("8443" if a.edge else "9443"),verify=context,
                         trust_env=False,follow_redirects=False,timeout=8) as client:
            ack=run_once(client,token,a.state,lambda seq,now:scenario(seq,now,a.scenario),model=Batch)
        print("QUEUED",ack["sequence"],"duplicate="+str(ack["duplicate"]))
    except AgentError as e:
        print("HOLD_SIEM_AGENT:",str(e));return 1
    except (OSError,ValueError):
        print("HOLD_SIEM_AGENT: LOCAL_CONFIGURATION");return 1
    return 0
if __name__=="__main__":raise SystemExit(main())
