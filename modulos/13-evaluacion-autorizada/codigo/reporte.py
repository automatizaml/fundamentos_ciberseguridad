"""Salida de informe reproducible con esquema cerrado y datos de aula."""
import csv
import io
import json
from dataclasses import dataclass
from evidencia import ID
from matriz import Estado


@dataclass(frozen=True)
class Fila:
    id: str
    caso: str
    build: str
    estado: Estado
    evidencia: str
    prioridad: str


def validar(filas):
    if len({f.id for f in filas}) != len(filas):
        raise ValueError("identidad duplicada")
    for f in filas:
        if not all(isinstance(i,str) and ID.fullmatch(i) for i in (f.id, f.caso, f.build, f.evidencia)):
            raise ValueError("ID inválido")
        if not isinstance(f.estado, Estado) or f.prioridad not in ("P0","P1","P2","VALIDAR","VALIDAR_URGENTE","NA"):
            raise ValueError("estado/prioridad inválido")


def registros(filas):
    validar(filas)
    return [dict(id=f.id, caso=f.caso, build=f.build, estado=f.estado.value,
                 evidencia=f.evidencia, prioridad=f.prioridad) for f in sorted(filas,key=lambda x:x.id)]


def exportar(filas):
    r = registros(filas)
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=["id","caso","build","estado","evidencia","prioridad"], lineterminator="\n")
    writer.writeheader()
    writer.writerows(r)
    return json.dumps(r,sort_keys=True,ensure_ascii=True,separators=(",", ":")), buf.getvalue()


def demo():
    return exportar([Fila("H1","T2","B1",Estado.FALLA,"E1","P1")])


if __name__ == "__main__":
    for s in demo():
        print(s)
