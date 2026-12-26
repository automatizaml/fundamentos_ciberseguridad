"""Perfil de tipos equivalente a un mapping mínimo, no OpenSearch."""
from eventos import utc
import ipaddress
def validate(record,mapping):
    if set(record)-set(mapping): raise ValueError("unknown field")
    for k,v in record.items():
        t=mapping[k]
        if t=="keyword" and (not isinstance(v,str) or not v): raise ValueError(k)
        elif t=="long" and (type(v) is not int or not -(2**63)<=v<2**63): raise ValueError(k)
        elif t=="date": utc(v)
        elif t=="ip": ipaddress.ip_address(v)
        elif t not in {"keyword","long","date","ip"}: raise ValueError("type")
    return True
