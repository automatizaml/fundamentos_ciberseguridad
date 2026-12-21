"""Grafo de Compose y matriz de flujos REQUERIDOS; no sockets ni firewall."""
NETWORKS={"proxy":{"front"},"api":{"front","datos","jobs"},"db":{"datos"},"worker":{"jobs","indices"},"vector":{"indices"}}
ALLOW={("proxy","api",8080),("api","db",5432),("api","worker",9000),("worker","vector",6333)}
def reach(a,b):
    return a!=b and a in NETWORKS and b in NETWORKS and bool(NETWORKS[a]&NETWORKS[b])
def allow(a,b,port):return reach(a,b) and (a,b,port) in ALLOW
def demo():
    return {"proxy_api":allow("proxy","api",8080),"proxy_db":allow("proxy","db",5432),"api_db":allow("api","db",5432),"db_api_reachable":reach("db","api"),"db_api_required":allow("db","api",8080)}
if __name__=="__main__":print(demo())
