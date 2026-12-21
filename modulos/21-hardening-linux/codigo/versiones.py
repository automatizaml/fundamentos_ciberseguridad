"""dpkg compare-versions real sobre cadenas ficticias, sin leer paquetes."""
import subprocess
def ge(a,b):
    if a not in {"1:2.0-1","2.0-3","1.0~rc1","1.0","1.0-2+deb13u1","1.0-2"} or b not in {"1:2.0-1","2.0-3","1.0~rc1","1.0","1.0-2+deb13u1","1.0-2"}:raise ValueError("fixture")
    r=subprocess.run(["dpkg","--compare-versions",a,"ge",b],timeout=3,capture_output=True)
    if r.returncode not in (0,1):raise RuntimeError("dpkg")
    return r.returncode==0
def demo():
    return {"epoch":ge("1:2.0-1","2.0-3"),"rc":ge("1.0~rc1","1.0"),
            "revision":ge("1.0-2+deb13u1","1.0-2"),"igual":ge("1.0","1.0")}
if __name__=="__main__":print(demo())
