"""HTTP real propio de vida acotada: GET fijo, sin autenticación ni proxy."""
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection
from threading import Thread
import json
from proyeccion import proyectar,REGISTRO
class Servidor(HTTPServer):
    def get_request(self):
        s,a=super().get_request();s.settimeout(2);return s,a
class Handler(BaseHTTPRequestHandler):
    server_version="LabHTTP";sys_version=""
    def log_message(self,*args):pass
    def do_GET(self):
        if self.path=="/salud":status,d=200,{"estado":"ok"}
        elif self.path=="/resumen":status,d=200,proyectar(REGISTRO,"publico")
        else:status,d=404,{"error":"no disponible"}
        cuerpo=json.dumps(d,separators=(",",":"),ensure_ascii=True).encode()
        self.send_response(status)
        self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(cuerpo)))
        self.send_header("Cache-Control","no-store")
        self.send_header("X-Content-Type-Options","nosniff")
        self.send_header("Content-Security-Policy","default-src 'none'; frame-ancestors 'none'; base-uri 'none'")
        self.send_header("Connection","close")
        self.end_headers();self.wfile.write(cuerpo);self.close_connection=True
def ejecutar():
    rutas=("/salud","/resumen","/ausente")
    with Servidor(("127.0.0.1",0),Handler) as srv:
        srv.timeout=2
        def atender():
            for _ in rutas:srv.handle_request()
        hilo=Thread(target=atender,daemon=True);hilo.start()
        resultados=[]
        try:
            for ruta in rutas:
                c=HTTPConnection("127.0.0.1",srv.server_port,timeout=2)
                try:
                    c.request("GET",ruta);r=c.getresponse()
                    raw=r.read(2049)
                    if len(raw)>2048:raise ValueError("respuesta de aula demasiado grande")
                    h={k.lower():v for k,v in r.getheaders()}
                    resultados.append({"ruta":ruta,"status":r.status,"datos":json.loads(raw),
                      "tipo":h["content-type"],"cache":h["cache-control"],
                      "nosniff":h["x-content-type-options"],"csp":h["content-security-policy"],
                      "longitud_ok":int(h["content-length"])==len(raw),
                      "hsts":"strict-transport-security" in h})
                finally:c.close()
        finally:
            hilo.join(7)
            if hilo.is_alive():raise RuntimeError("servidor no finalizó")
        return resultados
def ejemplo():return ejecutar()
if __name__=="__main__":print(json.dumps(ejemplo(),ensure_ascii=False,indent=2))
