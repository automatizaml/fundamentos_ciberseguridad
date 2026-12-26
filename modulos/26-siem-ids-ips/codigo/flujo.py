"""Clave canónica de tupla para comparar sentidos. NO Community ID."""
import ipaddress
def key(src,sport,dst,dport,proto):
    if proto not in {"TCP","UDP"} or any(type(p) is not int or not 0<=p<=65535 for p in (sport,dport)): raise ValueError("tuple")
    a=ipaddress.ip_address(src); b=ipaddress.ip_address(dst)
    if a.version!=b.version: raise ValueError("mixed families")
    return (proto,a.version,tuple(sorted(((int(a),sport),(int(b),dport)))))
