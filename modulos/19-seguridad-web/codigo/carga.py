"""Carga de texto plano en memoria y lectura acotada. No parser PDF ni AV."""
import hashlib,io
MAX=4096
def recibir(f,tipo):
    if tipo!="text/plain":raise ValueError("tipo no permitido")
    out=bytearray()
    while len(out)<=MAX:
        b=f.read(min(256,MAX+1-len(out)))
        if not isinstance(b,bytes):raise ValueError("flujo")
        if not b:break
        if len(b)>256:raise ValueError("lectura")
        out.extend(b)
        if len(out)>MAX:raise ValueError("tamaño")
    try:s=bytes(out).decode("utf-8",errors="strict")
    except UnicodeDecodeError as e:raise ValueError("codificación") from e
    if not s or any(ord(ch)<32 and ch not in "\n\t\r" for ch in s):raise ValueError("texto")
    return {"bytes":len(out),"sha256":hashlib.sha256(out).hexdigest(),"tipo":"text/plain","estado":"CUARENTENA"}
def ejemplo():return recibir(io.BytesIO("Contrato de aula\n".encode()),"text/plain")
if __name__=="__main__":print(ejemplo())
