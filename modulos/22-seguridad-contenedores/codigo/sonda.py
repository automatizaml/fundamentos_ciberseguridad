"""Compilación estática real de código C propio, prueba nativa, NO Docker."""
from pathlib import Path
import tempfile,subprocess
SRC=Path(__file__).resolve().parent.parent/"referencia"/"probe.c"
def run(*args):
    r=subprocess.run(args,check=True,capture_output=True,text=True,timeout=30)
    return r.stdout
def demo():
    with tempfile.TemporaryDirectory() as d:
        binary=Path(d)/"probe"
        run("gcc","-std=c11","-O2","-Wall","-Wextra","-Werror","-static","-o",str(binary),str(SRC))
        ph=run("readelf","-l",str(binary));out=run(str(binary)).strip()
        vals=dict(e.split("=") for e in out.split())
        return {"sin_interp":"INTERP" not in ph,"no_root":vals["uid_no_root"]=="1","gid_no_root":vals["gid_no_root"]=="1","nnp_observado":vals["nnp"] in ("0","1"),"root_ro_observado":vals["root_ro"] in ("0","1"),"docker":False}
if __name__=="__main__":print(demo())
