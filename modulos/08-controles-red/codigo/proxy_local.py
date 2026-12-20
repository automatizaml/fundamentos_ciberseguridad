"""Demostración HTTP local de dos tramos propios; no es proxy general.
Servidor backend y gateway de vida acotada, puertos efímeros, solo loopback.
No acepta URL de destino dinámica, no reenvía cabeceras originales ni cuerpos.
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
from http.client import HTTPConnection
from threading import Thread
from contextlib import ExitStack

HOST="portal.example.invalid"

class LocalServer(HTTPServer):
    timeout=2
    def get_request(self):
        conn,addr=super().get_request()
        conn.settimeout(2)
        return conn,addr


class Base(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def contestar(self,status,body):
        self.send_response(status)
        self.send_header("Content-Type","text/plain; charset=utf-8")
        self.send_header("Content-Length",str(len(body)))
        self.end_headers()
        self.wfile.write(body)

class Backend(Base):
    def do_GET(self):
        if self.path!="/interno/salud" or self.headers.get("X-Forwarded-For")!="127.0.0.1":
            return self.contestar(403,b"denegado")
        self.contestar(200,b"backend-sintetico")

def crear_gateway(backend_port):
    class Gateway(Base):
        def do_GET(self):
            if self.headers.get("Host")!=HOST or self.path!="/salud":
                return self.contestar(404,b"fuera-de-contrato")
            c=HTTPConnection("127.0.0.1",backend_port,timeout=2)
            try:
                c.request("GET","/interno/salud",headers={"X-Forwarded-For":self.client_address[0]})
                r=c.getresponse()
                body=r.read(128)
                if r.status!=200 or body!=b"backend-sintetico":
                    return self.contestar(502,b"backend-no-esperado")
                self.contestar(200,body)
            except OSError:
                self.contestar(502,b"backend-no-disponible")
            finally:
                c.close()
    return Gateway


def ejecutar(host=HOST,path="/salud"):
    # Siempre sockets propios, únicamente una solicitud. Los threads tienen timeout.
    with ExitStack() as stack:
        b=stack.enter_context(LocalServer(("127.0.0.1",0),Backend))
        g=stack.enter_context(LocalServer(("127.0.0.1",0),crear_gateway(b.server_port)))
        tb=Thread(target=b.handle_request,daemon=True);tg=Thread(target=g.handle_request,daemon=True)
        tb.start();tg.start()
        c=HTTPConnection("127.0.0.1",g.server_port,timeout=2)
        try:
            c.request("GET",path,headers={"Host":host,"X-Forwarded-For":"198.51.100.9"})
            r=c.getresponse()
            return r.status,r.read(128)
        finally:
            c.close()
            tg.join(3);tb.join(3)

if __name__=="__main__":
    print(ejecutar())
    print(ejecutar(path="/otro"))
