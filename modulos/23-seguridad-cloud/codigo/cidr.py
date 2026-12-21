"""Cálculo CIDR con ipaddress real, sólo direcciones de documentación/privadas."""
from ipaddress import ip_network,ip_address
def validate(parent,children):
    p=ip_network(parent);ns=[ip_network(x) for x in children]
    return all(x.version==p.version and x.subnet_of(p) for x in ns) and not any(a.overlaps(b) for i,a in enumerate(ns) for b in ns[i+1:] if a.version==b.version)
def demo():
    p="10.42.0.0/16";subs=["10.42.10.0/24","10.42.20.0/24","10.42.30.0/24"]
    return {"validas":validate(p,subs),"solapadas":validate(p,[subs[0],"10.42.10.128/25"]),"total_ipv4":ip_network(subs[0]).num_addresses,"total_ipv6":ip_network("2001:db8::/64").num_addresses}
if __name__=="__main__":print(demo())
