"""Detecta cobertura total de reglas individuales (no equivalencia global).
Solo política de primer match del ejercicio, no analiza sintaxis del kernel.
"""
from ipaddress import ip_network
from politica import Regla


def cubre(a,b):
    if a.cadena!=b.cadena or a.proto not in {"any",b.proto}:
        return False
    sa,sb=ip_network(a.src),ip_network(b.src)
    da,db=ip_network(a.dst),ip_network(b.dst)
    if sa.version!=sb.version or not sb.subnet_of(sa) or not db.subnet_of(da):
        return False
    if a.puertos is None:
        return True
    inferior,superior=b.puertos or (1,65535)
    return a.puertos[0]<=inferior and superior<=a.puertos[1]


def auditar(reglas):
    if len({r.id for r in reglas})!=len(reglas):
        raise ValueError("identificadores duplicados")
    hallazgos=[]
    for i,b in enumerate(reglas):
        for a in reglas[:i]:
            if cubre(a,b):
                hallazgos.append({"anterior":a.id,"oculta":b.id,
                                  "tipo":"redundante" if a.accion==b.accion else "conflicto"})
                break
    return hallazgos


if __name__=="__main__":
    print(auditar([
        Regla("deny-db","forward","10.8.0.0/16","10.8.3.0/24","tcp","deny",(5432,5432)),
        Regla("allow-app","forward","10.8.2.0/24","10.8.3.20/32","tcp","allow",(5432,5432)),
        Regla("otra-familia","forward","::/0","2001:db8:8::20/128","tcp","allow",(5432,5432))
    ]))
