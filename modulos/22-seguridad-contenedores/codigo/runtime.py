"""Contrato parcial de runtime OCI; no inicia contenedor ni interpreta config ajena."""
BASE={"uid":10001,"gid":10001,"nnp":True,"readonly":True,"capabilities":[],"namespaces":["mount","pid","network","ipc","uts"],"seccomp":"default","privileged":False}
def evaluate(p):
    checks={"uid":type(p.get("uid")) is int and p["uid"]>0,"gid":type(p.get("gid")) is int and p["gid"]>0,"nnp":p.get("nnp") is True,
    "readonly":p.get("readonly") is True,"caps":p.get("capabilities")==[],"namespaces":set(p.get("namespaces",[]))>=set(BASE["namespaces"]),
    "seccomp":p.get("seccomp")=="default","privileged":p.get("privileged") is False}
    return sorted(k for k,v in checks.items() if not v)
def demo():return {"base":evaluate(BASE),"rechazado":evaluate(BASE|{"uid":0,"privileged":True})}
if __name__=="__main__":print(demo())
