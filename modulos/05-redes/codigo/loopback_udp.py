"""Envía un único datagrama entre sockets propios, limitado a 127.0.0.1."""
import argparse
import socket

LOCAL = "127.0.0.1"
MENSAJE = b"SAD-loopback-demo"


def observar(pausa=False) -> dict:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as receptor, socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as emisor:
        receptor.bind((LOCAL, 0))
        emisor.bind((LOCAL, 0))
        receptor.settimeout(2)
        emisor.settimeout(2)
        destino = receptor.getsockname()
        origen = emisor.getsockname()
        if pausa:
            print(f"Solo loopback, destino UDP {destino[1]}, origen UDP {origen[1]}")
            input("Si captura está autorizada y preparada, pulsa Enter para enviar uno: ")
        enviados = emisor.sendto(MENSAJE, destino)
        recibido, remoto = receptor.recvfrom(128)
        if remoto != origen or recibido != MENSAJE or enviados != len(MENSAJE):
            raise ValueError("datagrama distinto del experimento")
        return {"origen": origen, "destino": destino, "bytes": len(recibido), "coincide": True}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--pausa", action="store_true")
    print(observar(p.parse_args().pausa))
