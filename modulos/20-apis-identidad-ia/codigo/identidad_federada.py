"""Vínculo federado estable por issuer+subject, no correo ni nombre."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Vinculo:
    uid:str;tenant:str;activo:bool
VINCULOS={("https://id.lab.test","p-1"):Vinculo("u1","A",True),
          ("https://id2.lab.test","p-1"):Vinculo("u2","B",True),
          ("https://id.lab.test","p-3"):Vinculo("u3","A",False)}
def vincular(issuer,sub,tenant):
    v=VINCULOS.get((issuer,sub))
    return v.uid if v and v.activo and v.tenant==tenant else None
def demo():
    return {"primero":vincular("https://id.lab.test","p-1","A"),
            "segundo":vincular("https://id2.lab.test","p-1","B"),
            "cruce":vincular("https://id.lab.test","p-1","B"),
            "baja":vincular("https://id.lab.test","p-3","A")}
if __name__=="__main__":print(demo())
