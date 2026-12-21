"""Dos units de fixture, systemd-analyze verify, sin iniciar servicios."""
import subprocess,tempfile
from pathlib import Path
from unidad import UNIT
def verificar(path):
    r=subprocess.run(["systemd-analyze","verify","--man=no","--generators=no","--recursive-errors=no",str(path)],
       capture_output=True,text=True,timeout=15)
    return r.returncode==0
def demo():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"valida-aula.service";q=Path(d)/"incompleta-aula.service"
        p.write_text(UNIT);q.write_text("[Unit]\nDescription=Fixture incompleto\nDefaultDependencies=no\n[Service]\nType=oneshot\n")
        return {"valida":verificar(p),"sin_exec":verificar(q),"iniciado":False}
if __name__=="__main__":print(demo())
