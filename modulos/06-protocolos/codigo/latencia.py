"""Aritmética de tiempos sintéticos para separar etapas de una solicitud."""
from math import isfinite

ETAPAS=("dns","tcp","tls","ttfb","descarga")

def descomponer(tiempos, reutilizada=False):
    """Marcas acumuladas en ms: t0=0, dns,tcp,tls,primer byte,último byte.
    Sin conexión reutilizada: DNS/TCP/TLS pueden existir; en reutilizada se modelan cero.
    """
    if len(tiempos)!=6 or any(type(v) not in (int,float) or not isfinite(v) for v in tiempos):
        raise ValueError("seis marcas finitas")
    if tiempos[0]!=0 or any(a>b for a,b in zip(tiempos,tiempos[1:])):
        raise ValueError("marcas no monótonas")
    if reutilizada and tuple(tiempos[:4])!=(0,0,0,0):
        raise ValueError("modelo reutilizado sin nuevas fases")
    return {**dict(zip(ETAPAS,[b-a for a,b in zip(tiempos,tiempos[1:])])),"total":tiempos[-1]}


if __name__=="__main__":
    print(descomponer([0,18,48,78,158,178]))
    print(descomponer([0,0,0,0,80,100],True))
