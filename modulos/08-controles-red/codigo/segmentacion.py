"""Matriz de flujos directos: no infiere acceso transitivo.
Cada tramo requiere autorización propia; no simula routing ni tráfico.
"""
from dataclasses import dataclass

@dataclass(frozen=True,order=True)
class Arista:
    origen: str
    destino: str
    servicio: str

ZONAS={"internet","proxy","app","datos","gestion","backup"}
REQUERIDOS={
    Arista("internet","proxy","https"),
    Arista("proxy","app","api-tls"),
    Arista("app","datos","postgres-tls"),
    Arista("gestion","app","ssh"),
    Arista("backup","datos","backup-lectura"),
}
PROHIBIDOS={
    Arista("internet","datos","postgres-tls"),
    Arista("proxy","datos","postgres-tls"),
    Arista("datos","internet","https"),
    Arista("app","gestion","ssh"),
    Arista("app","backup","backup-escritura"),
}


def verificar(actual,requeridos=REQUERIDOS,prohibidos=PROHIBIDOS):
    actual=set(actual); requeridos=set(requeridos); prohibidos=set(prohibidos)
    if requeridos&prohibidos:
        raise ValueError("contrato contradictorio")
    for a in actual|requeridos|prohibidos:
        if a.origen not in ZONAS or a.destino not in ZONAS or not a.servicio or a.origen==a.destino:
            raise ValueError("zona/servicio")
    return {"faltantes":sorted(requeridos-actual),"prohibidos":sorted(actual&prohibidos),
            "sin_justificacion":sorted(actual-requeridos-prohibidos)}


if __name__=="__main__":
    real=(REQUERIDOS-{Arista("backup","datos","backup-lectura")}) | {Arista("proxy","datos","postgres-tls")}
    print(verificar(real))
    print(verificar(REQUERIDOS))
