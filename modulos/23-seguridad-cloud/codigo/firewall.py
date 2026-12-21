"""SG stateful y ACL ordenada stateless de fixture; no sockets."""
from ipaddress import ip_address,ip_network
RULES=[(10,"deny","192.0.2.64/26",443),(20,"allow","192.0.2.0/24",443)]
def nacl(src,port,rules=RULES):
    a=ip_address(src)
    for _,effect,net,p in sorted(rules):
        n=ip_network(net)
        if n.version==a.version and a in n and p==port:return effect=="allow"
    return False
def sg(src,dst,port,reverse_established=False):
    return reverse_established or (src,dst,port) in {("proxy","api",8080),("api","db",5432)}
def demo():return {"acl_allow":nacl("192.0.2.5",443),"acl_deny":nacl("192.0.2.70",443),"db":sg("proxy","db",5432),"return":sg("db","api",49152,True),"new_reverse":sg("db","api",49152)}
if __name__=="__main__":print(demo())
