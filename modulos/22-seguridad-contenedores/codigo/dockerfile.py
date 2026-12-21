"""Validador deliberadamente parcial de Dockerfile fixture, no parser de Docker."""
from oci import digest
BASE="registry.aula.invalid/base@"+digest(b"base-ficticia")
TEXT=f"FROM {BASE}\nWORKDIR /app\nCOPY app.py /app/app.py\nUSER 10001:10001\nENTRYPOINT [\"/usr/bin/python3\",\"/app/app.py\"]\n"
def check(text):
    lines=[x.strip() for x in text.splitlines() if x.strip() and not x.lstrip().startswith("#")]
    flags=[]
    if not lines or lines[0]!="FROM "+BASE:flags.append("base")
    if "USER 10001:10001" not in lines:flags.append("usuario")
    if not lines or lines[-1]!='ENTRYPOINT ["/usr/bin/python3","/app/app.py"]':flags.append("entrypoint")
    if any(x not in TEXT.splitlines() for x in lines):flags.append("fuera_perfil")
    if lines!=TEXT.strip().splitlines() and not flags:flags.append("orden_o_ausencia")
    return sorted(flags)
def demo():return {"aceptado":check(TEXT),"rechazado":check(TEXT.replace(BASE,"base:latest").replace("10001:10001","0"))}
if __name__=="__main__":print(demo())
