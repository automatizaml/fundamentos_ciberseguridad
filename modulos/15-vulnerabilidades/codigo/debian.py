"""Comparaciones reales dpkg exclusivamente sobre pares fijos de aula."""
import shutil,subprocess
PARES=(("1.2-1","1.2-2"),("1.2~rc1-1","1.2-1"),("1:1.0-1","2.0-1"),("1.2-1","1.2-1"),("1.2-1ubuntu1","1.2-1ubuntu2"),("1.2-1","1.2-1+deb12u1"))
def comparar(indice):
    if type(indice) is not int or not 0<=indice<len(PARES):raise ValueError("indice")
    exe=shutil.which("dpkg")
    if not exe:return None
    a,b=PARES[indice]
    for op,resultado in (("lt",-1),("eq",0),("gt",1)):
        p=subprocess.run([exe,"--compare-versions",a,op,b],capture_output=True,timeout=5,check=False)
        if p.returncode==0:return resultado
        if p.returncode!=1:raise RuntimeError("dpkg error")
    raise RuntimeError("comparador inconsistente")
def demo():return [comparar(i) for i in range(len(PARES))]
if __name__=="__main__":print(demo())
