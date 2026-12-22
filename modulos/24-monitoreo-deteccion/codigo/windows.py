"""Normalización de registros Windows sintéticos (no consulta de Event Log)."""
def normalize(e):
    if e.get("provider")!="Microsoft-Windows-Security-Auditing" or e.get("event_id") not in (4624,4625,1102):raise ValueError("fuente")
    return {"source":"windows-security","kind":{4624:"logon_success",4625:"logon_failure",1102:"audit_log_cleared"}[e["event_id"]],
            "host":e["host"],"record":e["record"]}
def demo():return normalize({"provider":"Microsoft-Windows-Security-Auditing","event_id":4625,"host":"lab-win","record":12})
if __name__=="__main__":print(demo())
