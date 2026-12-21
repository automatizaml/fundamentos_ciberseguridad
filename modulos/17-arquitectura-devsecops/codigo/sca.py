"""Comparación de lock ficticio con avisos exactos de aula, nunca descarga."""
import re,hashlib
LOCK={"lab-util":{"version":"1.2.0","sha256":hashlib.sha256(b"lab-util-1.2.0").hexdigest()},
      "lab-parser":{"version":"2.0.0","sha256":hashlib.sha256(b"lab-parser-2.0.0").hexdigest()}}
AVISOS=({"id":"LAB-001","paquete":"lab-util","afectadas":["1.1.0"],"severidad":"ALTA"},
        {"id":"LAB-002","paquete":"lab-parser","afectadas":["1.9.0"],"severidad":"MEDIA"})
def validar(lock):
    faltas=[]
    for nombre,d in lock.items():
        if (type(nombre) is not str or not re.fullmatch(r"lab-[a-z]+",nombre) or set(d)!={"version","sha256"}
            or type(d["version"]) is not str or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+",d["version"])
            or type(d["sha256"]) is not str or not re.fullmatch(r"[0-9a-f]{64}",d["sha256"])):faltas.append(nombre)
    return sorted(faltas)
def comparar(lock,avisos,actual):
    if validar(lock):return {"estado":"LOCK_INVALIDO","hallazgos":[]}
    if actual is not True:return {"estado":"SIN_DATOS_VIGENTES","hallazgos":[]}
    hallazgos=sorted(a["id"] for a in avisos if a["paquete"] in lock and lock[a["paquete"]]["version"] in a["afectadas"])
    return {"estado":"HALLAZGOS" if hallazgos else "SIN_COINCIDENCIAS_EN_FIXTURE","hallazgos":hallazgos}
def ejemplo():return comparar(LOCK,AVISOS,True)
if __name__=="__main__":print(ejemplo())
