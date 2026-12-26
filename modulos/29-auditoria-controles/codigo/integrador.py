import json
from pathlib import Path
import plan,evaluacion as ev,controles as c
ROOT=Path(__file__).resolve().parents[1]/"fixtures"
def run():
    d=json.loads((ROOT/"caso.json").read_text())
    results={k:ev.control_verdict(v,d["tests"][k]) for k,v in d["required"].items()}
    return {"pairs":len(plan.matrix(d["criteria"],d["assets"])),"controls":results,"metrics":ev.dashboard(list(results.values())),
            "backup_lab":c.backup_contract(),"tenant_lab":c.tenant_contract(),"gate":c.audit_gate(results,d["critical"],True,False)}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
