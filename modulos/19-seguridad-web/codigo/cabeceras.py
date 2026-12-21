"""Política de respuestas del portal de aula; valores explícitos, no HSTS en HTTP local."""
from csp import ESTATICA
BASE={"Content-Security-Policy":ESTATICA,"X-Content-Type-Options":"nosniff","Referrer-Policy":"no-referrer",
 "X-Frame-Options":"DENY","Cache-Control":"no-store","Permissions-Policy":"camera=(), microphone=(), geolocation=()"}
def revisar(h):
    return [k for k,v in BASE.items() if h.get(k)!=v]
def ejemplo():return {"base":revisar(BASE),"sin_csp":revisar({k:v for k,v in BASE.items() if k!="Content-Security-Policy"})}
if __name__=="__main__":print(ejemplo())
