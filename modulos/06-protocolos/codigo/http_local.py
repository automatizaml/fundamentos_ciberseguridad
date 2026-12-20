"""HTTP/1.1 con servidor y cliente propios, de vida acotada, sin archivos ni red externa."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from http.client import HTTPConnection
import json
import argparse
import threading

HOST="127.0.0.1"
CUERPO=b'{"estado":"ok","servicio":"sad-demo"}'


class Handler(BaseHTTPRequestHandler):
    protocol_version="HTTP/1.1"
    def log_message(self, *args): pass
    def setup(self):
        self.request.settimeout(2)
        super().setup()
    def _enviar(self, codigo, cuerpo, encabezados=()):
        self.send_response(codigo)
        self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(cuerpo)))
        self.send_header("Cache-Control","no-store")
        self.send_header("Connection","close")
        for k,v in encabezados: self.send_header(k,v)
        self.end_headers()
        if self.command!="HEAD": self.wfile.write(cuerpo)
        self.close_connection=True
    def do_GET(self):
        if self.path=="/health":
            self._enviar(200,CUERPO)
        else:
            self._enviar(404,b'{"error":"no encontrado"}')
    def do_HEAD(self): self.do_GET()
    def do_POST(self): self._enviar(405,b'{"error":"metodo"}',[("Allow","GET, HEAD")])


def consultar(metodo="GET",ruta="/health"):
    # Casos fijos exclusivamente propios; no URL arbitraria ni autenticación real.
    if (metodo,ruta) not in {("GET","/health"),("HEAD","/health"),("GET","/ausente"),("POST","/health")}:
        raise ValueError("caso fuera del laboratorio")
    with HTTPServer((HOST,0),Handler) as srv:
        srv.timeout=2
        hilo=threading.Thread(target=srv.handle_request)
        hilo.start()
        c=HTTPConnection(HOST,srv.server_port,timeout=2)
        try:
            c.request(metodo,ruta)
            r=c.getresponse()
            b=r.read(1025)
            if len(b)>1024: raise ValueError("respuesta fuera de alcance")
            return {"metodo":metodo,"ruta":ruta,"status":r.status,
                    "longitud_declarada":int(r.getheader("Content-Length")),
                    "bytes_recibidos":len(b),"cache":r.getheader("Cache-Control"),
                    "allow":r.getheader("Allow"),"json":json.loads(b) if b else None}
        finally:
            c.close(); hilo.join(3)
            if hilo.is_alive(): raise RuntimeError("hilo no terminó")


def manual():
    # Una solicitud como máximo; únicamente loopback, timeout de espera.
    with HTTPServer((HOST,0),Handler) as srv:
        srv.timeout=60
        print(f"http://127.0.0.1:{srv.server_port}/health",flush=True)
        srv.handle_request()


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--manual",action="store_true",help="una solicitud local propia en 60 s")
    if parser.parse_args().manual:
        manual()
    else:
        for m,p in (("GET","/health"),("HEAD","/health"),("GET","/ausente"),("POST","/health")):
            print(consultar(m,p))
