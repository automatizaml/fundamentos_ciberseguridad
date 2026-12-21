"""Evalúa especificación LONG de puertos de fixture; no analiza Docker real."""
import ipaddress
def exposure(binding):
    if not isinstance(binding,dict) or set(binding)!={"host_ip","published","target","protocol"}:return "REVISAR"
    try: ip=ipaddress.ip_address(binding["host_ip"])
    except ValueError:return "REVISAR"
    if binding["protocol"] not in ("tcp","udp") or not all(type(binding[x]) is int and 1<=binding[x]<=65535 for x in ("published","target")):return "REVISAR"
    return "LOOPBACK" if ip.is_loopback else "TODAS_INTERFACES" if ip.is_unspecified else "INTERFAZ_REVISAR"
def demo():
    d={"host_ip":"127.0.0.1","published":8443,"target":8080,"protocol":"tcp"}
    return {"local":exposure(d),"v4":exposure(d|{"host_ip":"0.0.0.0"}),"v6":exposure(d|{"host_ip":"::"})}
if __name__=="__main__":print(demo())
