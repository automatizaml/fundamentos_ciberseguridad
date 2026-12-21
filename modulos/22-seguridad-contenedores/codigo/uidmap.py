"""Traducción de UID en rangos de aula; no aplica user namespaces."""
RANGES=[(0,100000,65536)]
def translate(uid,ranges=RANGES):
    if not isinstance(uid,int) or isinstance(uid,bool) or uid<0:raise ValueError("uid")
    hit=[o+uid-i for i,o,n in ranges if i<=uid<i+n]
    return hit[0] if len(hit)==1 else None
def demo():return {"root":translate(0),"app":translate(10001),"ultimo":translate(65535),"sin_mapa":translate(65536)}
if __name__=="__main__":print(demo())
