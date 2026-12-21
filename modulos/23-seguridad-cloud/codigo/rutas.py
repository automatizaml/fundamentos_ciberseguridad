"""Longest prefix match de rutas de fixture; no modifica red."""
from ipaddress import ip_address,ip_network
ROUTES=[("0.0.0.0/0","nat"),("10.42.0.0/16","local"),("10.42.30.0/24","private"),("::/0","deny"),("2001:db8:1::/48","local-v6")]
def choose(dest,routes=ROUTES):
    a=ip_address(dest);hit=[(ip_network(n).prefixlen,t) for n,t in routes if ip_network(n).version==a.version and a in ip_network(n)]
    if not hit:return None
    best=max(x[0] for x in hit);winners={t for p,t in hit if p==best}
    return next(iter(winners)) if len(winners)==1 else None
def demo():return {"db":choose("10.42.30.7"),"publico":choose("192.0.2.5"),"v6":choose("2001:db8:1::5"),"v6_otro":choose("2001:db8:2::5")}
if __name__=="__main__":print(demo())
