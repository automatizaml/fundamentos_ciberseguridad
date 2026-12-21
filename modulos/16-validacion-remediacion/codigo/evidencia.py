"""Evidencia canónica acotada, manifiesto de integridad, no firma."""
import json,hashlib
def canonico(d):
    return json.dumps(d,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode("utf-8")
def digest(d):return hashlib.sha256(canonico(d)).hexdigest()
def manifiesto(filas):
    ids=set();m=[]
    for fila in filas:
        if set(fila)!={"caso","revision","contrato","observacion","resultado"}:raise ValueError("campos de evidencia")
        if fila["caso"] in ids:raise ValueError("caso duplicado")
        ids.add(fila["caso"])
        m.append({"caso":fila["caso"],"sha256":digest(fila)})
    return sorted(m,key=lambda x:x["caso"])
def verificar(filas,esperado):return manifiesto(filas)==esperado
def ejemplo():
    f=[{"caso":"C-1","revision":"lab-v2","contrato":"R-01","observacion":"404,0 cambios","resultado":"PASA"}]
    m=manifiesto(f)
    return {"digest":m[0]["sha256"],"valido":verificar(f,m),
            "alterado":verificar([{**f[0],"resultado":"FALLA"}],m)}
if __name__=="__main__":print(ejemplo())
