"""Observa exclusivamente los sockets IPv4 propios; no conecta ni transmite."""
import socket
import os
import sys
import subprocess
import shutil
from pathlib import Path
from ipaddress import IPv4Address


def fila_propia(texto,inode):
    # /proc/self/net/tcp es del namespace, no del PID: filtrar ANTES de
    # decodificar o retornar direcciones. No mostrar ninguna fila ajena.
    filas=[]
    for l in texto.splitlines()[1:]:
        c=l.split()
        if len(c)<10 or c[9]!=str(inode):
            continue
        addr,port=c[1].split(":")
        if len(addr)!=8 or len(port)!=4:
            raise ValueError("formato /proc inesperado")
        ip=str(IPv4Address(int(addr,16).to_bytes(4,sys.byteorder)))
        filas.append((ip,int(port,16),c[3]))
    if len(filas)!=1:
        raise ValueError("socket propio ausente o duplicado")
    return filas[0]


def ss_propio(s,protocolo):
    """Consulta local con filtro fijo al socket recién ligado; no muestra salida cruda."""
    if not shutil.which("ss"):
        return None
    ip,pt=s.getsockname()
    if ip!="127.0.0.1" or protocolo not in {"tcp","udp"}:
        raise ValueError("solo fixture propio")
    r=subprocess.run(["ss","-H","-l","-n","-4","-t" if protocolo=="tcp" else "-u",
                      f"src 127.0.0.1 and sport = :{pt}"],
                     capture_output=True,text=True,timeout=2,check=True)
    # Las columnas locales de la salida -ln contienen el endpoint local.
    local=f"127.0.0.1:{pt}"
    return any(local in linea.split() for linea in r.stdout.splitlines())


def ejecutar():
    if sys.platform!="linux":raise RuntimeError("solo Linux /proc")
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as tcp, socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as udp:
        tcp.bind(("127.0.0.1",0))
        tcp.listen(1)
        udp.bind(("127.0.0.1",0))
        resultados={}
        for etiqueta,s in (("tcp",tcp),("udp",udp)):
            inode=os.fstat(s.fileno()).st_ino
            ip,pt,estado=fila_propia(Path("/proc/self/net/"+etiqueta).read_text(),inode)
            esperado=s.getsockname()
            resultados[etiqueta]={"loopback":ip=="127.0.0.1",
                "coincide":(ip,pt)==esperado,"acepta":bool(s.getsockopt(socket.SOL_SOCKET,socket.SO_ACCEPTCONN)),
                "estado_kernel":estado,"ss_coincide":ss_propio(s,etiqueta)}
        # Los números de puerto/inode son efímeros y no se exportan.
        return resultados


if __name__=="__main__":
    print(ejecutar())
