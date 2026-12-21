"""Subconjunto SemVer 2.0 para versiones de aula, no PEP440 ni dpkg."""
import re
from functools import cmp_to_key
P=re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?",re.ASCII)
def parse(v):
    if not isinstance(v,str) or len(v)>128:raise ValueError("version")
    m=P.fullmatch(v)
    if not m:raise ValueError("version")
    pre=tuple(m[4].split(".")) if m[4] else ()
    if any(x.isdigit() and len(x)>1 and x[0]=="0" for x in pre):raise ValueError("cero inicial")
    return tuple(map(int,m.group(1,2,3))),pre
def signo(a,b):return (a>b)-(a<b)
def cmp(a,b):
    x,p=parse(a);y,q=parse(b)
    if x!=y:return signo(x,y)
    if not p or not q:return signo(not p,not q)
    for l,r in zip(p,q):
        if l==r:continue
        if l.isdigit() and r.isdigit():return signo(int(l),int(r))
        if l.isdigit()!=r.isdigit():return -1 if l.isdigit() else 1
        return signo(l,r)
    return signo(len(p),len(q))
def en_rango(v,inicio,fin):
    if cmp(inicio,fin)>=0:raise ValueError("rango")
    return cmp(v,inicio)>=0 and cmp(v,fin)<0
def demo():
    return sorted(["1.9.0","1.10.0","1.10.0-rc.1","1.10.0+build"],key=cmp_to_key(cmp))
if __name__=="__main__":print(demo())
