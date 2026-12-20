"""Dos endpoints propios: framing binario con longitud prefijada sobre TCP real."""
import socket
import struct

MAX_MSG = 1024
HOST = "127.0.0.1"


def leer_exacto(sock, n: int) -> bytes:
    if type(n) is not int or not 0 <= n <= MAX_MSG:
        raise ValueError("lectura fuera de límite")
    partes = bytearray()
    while len(partes) < n:
        b = sock.recv(n-len(partes))
        if not b:
            raise EOFError("flujo terminó antes del tamaño esperado")
        partes.extend(b)
    return bytes(partes)


def codificar(msg: bytes) -> bytes:
    if type(msg) is not bytes or not 1 <= len(msg) <= MAX_MSG:
        raise ValueError("mensaje inválido")
    return struct.pack("!I",len(msg))+msg


def recibir(sock) -> bytes:
    largo = struct.unpack("!I",leer_exacto(sock,4))[0]
    if not 1 <= largo <= MAX_MSG:
        raise ValueError("longitud inválida")
    return leer_exacto(sock,largo)


def demo() -> dict:
    # Todos los sockets limitados a loopback; puerto asignado por el SO.
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as servidor:
        servidor.bind((HOST,0))
        servidor.listen(1)
        servidor.settimeout(2)
        destino = servidor.getsockname()
        with socket.create_connection(destino,timeout=2) as cliente:
            origen=cliente.getsockname()
            par, observado=servidor.accept()
            with par:
                par.settimeout(2)
                paquete=codificar(b"SAD-uno")+codificar(b"SAD-dos")
                # Escrituras deliberadamente divididas: no equivalen a segmentos.
                cliente.sendall(paquete[:2])
                cliente.sendall(paquete[2:])
                a,b=recibir(par),recibir(par)
                cliente.shutdown(socket.SHUT_WR)
                fin=par.recv(1)==b""
                par.sendall(codificar(b"OK"))
                respuesta=recibir(cliente)
                return {"origen":origen,"destino":destino,"peer":observado,
                        "mensajes":[a.decode(),b.decode()],"fin_escritura":fin,
                        "respuesta":respuesta.decode()}


if __name__ == "__main__":
    print(demo())
