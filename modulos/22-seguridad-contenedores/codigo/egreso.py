"""Política semántica de egress simbólico; no DNS ni conexiones."""
ALLOW={("api","proveedor-modelo",443),("worker","registro-documental",443)}
def check(s,d,p):return (s,d,p) in ALLOW
def demo():return {"api":check("api","proveedor-modelo",443),"db":check("db","proveedor-modelo",443),"otro":check("api","otro",443)}
if __name__=="__main__":print(demo())
