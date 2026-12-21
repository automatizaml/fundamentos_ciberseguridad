"""Declaración simple de procedencia, no autenticada y no SLSA certificada."""
from artefacto import sha,canonico,manifiesto,fuentes,construir_zip,comprobar
BUILDER="builder-lab-v1"
def declarar(archivos,blob):
    materiales=manifiesto(archivos)
    return {"builder":BUILDER,"fuentes":sha(canonico(materiales)),
            "subject":sha(blob),"materiales":materiales,"tipo":"ZIP_STORED"}
def verificar(declaracion,archivos,blob):
    return declaracion==declarar(archivos,blob) and comprobar(blob,manifiesto(archivos))
def ejemplo():
    f=fuentes();z=construir_zip(f);p=declarar(f,z)
    return {"coincide":verificar(p,f,z),"otro":verificar({**p,"builder":"otro"},f,z),
            "autenticada":False}
if __name__=="__main__":print(ejemplo())
