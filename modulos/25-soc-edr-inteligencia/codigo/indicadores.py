"""Canonicalización limitada de IOCs de ejemplo y tiempos, sin resolver DNS."""
import re,ipaddress
def canonical(kind,value):
    if kind=="sha256":
        if not re.fullmatch(r"[0-9a-fA-F]{64}",value):raise ValueError("hash")
        return value.lower()
    if kind=="domain":
        v=value.lower().removesuffix(".")
        if len(v)>253 or not all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?",p) for p in v.split(".")):raise ValueError("domain")
        return v
    if kind=="ip":return str(ipaddress.ip_address(value))
    raise ValueError("kind")
def active(ind,now):return not ind["revoked"] and ind["valid_from"]<=now<ind["valid_until"]
def match(ind,kind,value,now):
    return active(ind,now) and ind["kind"]==kind and canonical(kind,ind["value"])==canonical(kind,value)
IND=dict(kind="domain",value="lab.example",valid_from=10,valid_until=100,revoked=False)
def demo():return {"match":match(IND,"domain","LAB.EXAMPLE.",50),"expired":match(IND,"domain","lab.example",100),"revoked":match(IND|{"revoked":True},"domain","lab.example",50)}
if __name__=="__main__":print(demo())
