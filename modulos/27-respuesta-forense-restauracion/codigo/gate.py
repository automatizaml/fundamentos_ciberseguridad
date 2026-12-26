"""Comprueba resultados locales contra evidencia de demostración y suite.
No firma ni autoriza staging; un cambio de resultado se revisa."""
from pathlib import Path
import json,subprocess,sys
from demo import DEMO, ROOT
def run():
    expected=json.loads((ROOT/"demos-observadas.json").read_text())
    result={}
    for k,fn in DEMO.items():
        try:
            actual=json.loads(json.dumps(fn(),default=str))
            # El digest físico de SQLite puede variar por versión o layout.
            # Verificación del hash contra el archivo se ejecuta en test RestoreDisk.
            compare=lambda d:{x:v for x,v in d.items() if x!="sha256"}
            ok=(compare(actual)==compare(expected[k]) if k=="restore_disk" else actual==expected[k])
            result[k]="PASA_LOCAL" if ok else "REVISAR"
        except Exception:
            result[k]="REVISAR"
    suite=subprocess.run([sys.executable,"-B","-m","unittest","discover","-s","tests"],cwd=ROOT.parent,capture_output=True,text=True)
    stage={line.split("|",1)[0]:"NO_EJECUTADO" for line in (ROOT/"staging-ids.txt").read_text().splitlines() if line}
    return dict(local=result,local_pass=sum(v=="PASA_LOCAL" for v in result.values()),suite="PASS" if suite.returncode==0 else "FAIL",staging=stage,staging_pending=len(stage),state="PENDIENTE")
if __name__=="__main__": print(json.dumps(run(),indent=2,sort_keys=True))
