"""Transmisión local entre dos sockets conectados creados por el programa."""
import socket
import struct

MAX = 128
CABECERA = struct.Struct("!H")  # longitud uint16, orden de red


def enviar(s: socket.socket, texto: str) -> None:
    datos = texto.encode("utf-8")
    if not 1 <= len(datos) <= MAX:
        raise ValueError("tamaño de mensaje no permitido")
    s.sendall(CABECERA.pack(len(datos)) + datos)


def exactos(s: socket.socket, n: int) -> bytes:
    partes = bytearray()
    # El llamador solo solicita cabecera de 2 bytes o carga acotada a MAX.
    while len(partes) < n:
        pedazo = s.recv(n - len(partes))
        if not pedazo:
            raise EOFError("flujo cerrado antes de completar el mensaje")
        partes.extend(pedazo)
    return bytes(partes)


def recibir(s: socket.socket) -> str:
    (n,) = CABECERA.unpack(exactos(s, CABECERA.size))
    if not 1 <= n <= MAX:
        raise ValueError("longitud declarada no permitida")
    return exactos(s, n).decode("utf-8", errors="strict")


def demostracion() -> list[str]:
    a, b = socket.socketpair()
    with a, b:
        a.settimeout(2)
        b.settimeout(2)
        enviar(a, "estado: OK")
        enviar(a, "respaldo: á")
        return [recibir(b), recibir(b)]


if __name__ == "__main__":
    print(demostracion())
