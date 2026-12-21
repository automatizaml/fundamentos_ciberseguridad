"""Grafo de necesidades de conexión, no valida firewall real."""
ALLOW={("internet","edge",443),("edge","api",8080),("api","db",5432),("api","object",443),("worker","vector",6333),("admin","bastion",22),("bastion","api",22)}
def allowed(a,b,p):return (a,b,p) in ALLOW
def evaluate(observed):
    actual=set(observed);return {"faltan":sorted(ALLOW-actual),"sobran":sorted(actual-ALLOW)}
def demo():return {"https":allowed("internet","edge",443),"db_externa":allowed("internet","db",5432),"drift":evaluate(ALLOW|{("internet","db",5432)})}
if __name__=="__main__":print(demo())
