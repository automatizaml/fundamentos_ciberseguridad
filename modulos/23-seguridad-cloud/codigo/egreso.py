"""Autorización cerrada de destinos simbólicos requiriendo TLS; no DNS/red."""
ALLOW={("api","storage-aula",443),("worker","llm-aula",443),("worker","correo-aula",443)}
def allow(actor,dst,port,tls):
    return (actor,dst,port) in ALLOW and tls is True
def demo():return {"storage":allow("api","storage-aula",443,True),"db":allow("db","llm-aula",443,True),"sin_tls":allow("worker","llm-aula",443,False)}
if __name__=="__main__":print(demo())
