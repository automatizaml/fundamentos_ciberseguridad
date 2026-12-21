"""Plan de egreso cerrado con fixture DNS DOCUMENTAL, ninguna conexión ni DNS."""
from dataclasses import dataclass
from ipaddress import ip_address
@dataclass(frozen=True)
class Servicio:
    host:str
    ruta:str
    ips:tuple
DESTINOS={"catalogo":Servicio("catalogo.lab.test","/v1/estado",("192.0.2.10","2001:db8::10")),
          "estado":Servicio("estado.lab.test","/v1/estado",("192.0.2.20",))}
def plan(id,respuestas):
    if not isinstance(id,str) or id not in DESTINOS or type(respuestas) is not tuple or not respuestas or len(respuestas)>4:return None
    s=DESTINOS[id]
    try:
        if any(not isinstance(x,str) for x in respuestas):return None
        ips=tuple(str(ip_address(x)) for x in respuestas)
    except ValueError:return None
    if len(set(ips))!=len(ips) or not set(ips).issubset(s.ips):return None
    return {"host":s.host,"puerto":443,"ruta":s.ruta,"ips":ips,"red":"NO_CONECTAR_FIXTURE"}
def ejemplo():return {"valido":plan("catalogo",("192.0.2.10",)),"otro":plan("catalogo",("192.0.2.20",)),"sin_respuesta":plan("catalogo",())}
if __name__=="__main__":print(ejemplo())
