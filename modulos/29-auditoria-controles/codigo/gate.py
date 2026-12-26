import json,subprocess,sys
from pathlib import Path
from demo import DEMO
ROOT=Path(__file__).resolve().parents[1]/"fixtures"
def run():
    expected=json.loads((ROOT/"demos-observadas.json").read_text())
    local={}
    for k,fn in DEMO.items():
        try:local[k]="PASA_LOCAL" if json.loads(json.dumps(fn()))==expected[k] else "REVISAR"
        except Exception:local[k]="REVISAR"
    test=subprocess.run([sys.executable,"-B","-m","unittest","discover","-s","tests"],cwd=ROOT.parent,capture_output=True,text=True)
    stage={l.split("|",1)[0]:"NO_EJECUTADO" for l in (ROOT/"staging-ids.txt").read_text().splitlines() if l}
    return {"local":local,"local_pass":sum(v=="PASA_LOCAL" for v in local.values()),"suite":"PASS" if test.returncode==0 else "FAIL","staging":stage,"staging_pending":len(stage),"state":"PENDIENTE"}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
