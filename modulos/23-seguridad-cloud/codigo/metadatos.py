"""Política de metadatos simulada; no IP, HTTP, credenciales ni endpoint real."""
def access(actor,operation,session,required):
    if actor!="agent-aula" or operation!="read-config":return False
    return not required or session=="sesion-fixture"
def demo():return {"agent":access("agent-aula","read-config","sesion-fixture",True),"app":access("web","read-config","sesion-fixture",True),"sin_sesion":access("agent-aula","read-config",None,True)}
if __name__=="__main__":print(demo())
