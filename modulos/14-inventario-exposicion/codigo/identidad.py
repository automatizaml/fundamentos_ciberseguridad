"""Inventario por identificador de origen; IP y nombre son atributos mutables."""
from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Clave:
    proveedor: str
    cuenta: str
    region: str
    recurso: str

    def __post_init__(self):
        if not all(isinstance(x,str) and x and x==x.strip() for x in
                   (self.proveedor,self.cuenta,self.region,self.recurso)):
            raise ValueError("clave incompleta")


@dataclass(frozen=True)
class Activo:
    clave: Clave
    ambiente: str
    dueño: str
    nombre: str
    ip: str
    ciclo: str


def indexar(activos):
    salida={}
    for a in activos:
        if a.clave in salida:
            raise ValueError("clave duplicada: reconciliar antes")
        if a.ambiente not in {"lab","pre","prod-sim"} or a.ciclo not in {"activo","retirado","pendiente"}:
            raise ValueError("clasificación inválida")
        salida[a.clave]=a
    return salida


def colisiones(activos):
    # No fusiona por nombre o IP. Agrupa posibles coincidencias en ambiente.
    indexar(activos)
    grupos={}
    for a in activos:
        if a.ip and a.ciclo=="activo":
            grupos.setdefault((a.ambiente,a.ip),[]).append(a.clave)
    return {k:tuple(sorted(v)) for k,v in grupos.items() if len(v)>1}


def ejemplo():
    k1=Clave("LAB","A","R1","VM1")
    k2=Clave("LAB","B","R1","VM1")
    return [Activo(k1,"lab","equipo-a","api","192.0.2.10","activo"),
            Activo(k2,"lab","equipo-b","api","192.0.2.10","activo")]


def demo():
    a=ejemplo()
    return len(indexar(a)),len(colisiones(a))


if __name__=="__main__":
    print(demo())
