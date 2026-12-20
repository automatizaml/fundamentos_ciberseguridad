"""Prueba HTTP real acotada al servicio propio efímero (no scanner)."""
from http.server import HTTPServer, BaseHTTPRequestHandler
from http.client import HTTPConnection, HTTPException
from threading import Thread
import json
from matriz import Estado


CASOS = (("T1", "/health", "observador", 200),
         ("T2", "/estado", "lector", 200),
         ("T3", "/estado", "observador", 403))


def ejecutar(*, corregido=True):
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.0"

        def setup(self):
            self.request.settimeout(0.5)
            super().setup()

        def log_message(self, *args):
            pass

        def do_GET(self):
            permitido = self.path == "/health" or (
                self.path == "/estado" and self.headers.get("X-Rol-Aula") == "lector")
            estado = 200 if permitido else 403
            body = json.dumps({"fixture": "LAB-13", "permitido": permitido}).encode("ascii")
            self.send_response(estado)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            # Déficit inicial deliberado solo de política de caché de datos ficticios.
            if corregido or self.path == "/health":
                self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        server.timeout = 0.8
        puerto = server.server_address[1]

        def servir():
            for _ in CASOS:
                server.handle_request()

        worker = Thread(target=servir, daemon=True)
        worker.start()
        salida = []
        try:
            for id, path, rol, expectativa in CASOS:
                # No toma URL, hostname, puerto ni headers del usuario.
                c = HTTPConnection("127.0.0.1", puerto, timeout=0.8)
                try:
                    c.request("GET", path, headers={"X-Rol-Aula": rol})
                    r = c.getresponse()
                    raw = r.read(4097)
                    valid = len(raw) <= 4096
                    body = json.loads(raw) if valid else {}
                    if not isinstance(body, dict) or body.get("fixture") != "LAB-13":
                        resultado = Estado.INDETERMINADO
                    elif r.status != expectativa or body.get("permitido") is not (expectativa == 200):
                        resultado = Estado.FALLA
                    elif r.getheader("Cache-Control") != "no-store":
                        resultado = Estado.FALLA
                    else:
                        resultado = Estado.PASA
                    salida.append((id, resultado.value, r.status))
                except (OSError, ValueError, HTTPException):
                    salida.append((id, Estado.INDETERMINADO.value, None))
                finally:
                    c.close()
        finally:
            worker.join(timeout=4)
            if worker.is_alive():
                raise RuntimeError("servicio no terminó")
    return salida


if __name__ == "__main__":
    print("antes", ejecutar(corregido=False))
    print("después", ejecutar(corregido=True))
