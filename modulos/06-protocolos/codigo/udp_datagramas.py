"""Datagramas reales entre dos sockets del mismo proceso; simulación offline de pérdidas."""
import socket


def demo() -> dict:
    with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as rx, socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as tx:
        rx.bind(("127.0.0.1",0)); tx.bind(("127.0.0.1",0))
        rx.settimeout(2)
        destino=rx.getsockname()
        mensajes=[b"SAD-A",b"SAD-B"]
        for m in mensajes:
            tx.sendto(m,destino)
        recibidos=[rx.recvfrom(1024) for _ in mensajes]
        return {"origen":tx.getsockname(),"destino":destino,
                "mensajes":[m.decode() for m,p in recibidos],
                "pares_correctos":all(p==tx.getsockname() for m,p in recibidos)}


def observar_ids(esperados: list[int], recibidos: list[int]) -> dict:
    """Ids sintéticos, no simula red real; detecta huecos, duplicados, desorden."""
    if len(esperados)>1024 or len(recibidos)>1024 or len(set(esperados))!=len(esperados):
        raise ValueError("lista de referencia inválida")
    if any(type(x) is not int or x<0 for x in esperados+recibidos):
        raise ValueError("id inválido")
    presentes=set(); duplicados=[]; orden=[]; extra=[]
    for x in recibidos:
        if x in presentes:
            if x not in duplicados: duplicados.append(x)
        else:
            presentes.add(x)
            if x in esperados: orden.append(x)
            else: extra.append(x)
    rangos=[esperados.index(x) for x in orden]
    return {"faltantes":[x for x in esperados if x not in presentes],
            "duplicados":duplicados,"inesperados":extra,
            "desorden":rangos!=sorted(rangos)}


if __name__=="__main__":
    print(demo()); print(observar_ids([1,2,3,4],[2,1,2,4]))
