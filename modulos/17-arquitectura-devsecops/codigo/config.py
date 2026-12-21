"""Configuración declarativa de aula: no usa Docker ni archivos secretos."""
import re
BASE={"imagen":"lab-app@sha256:"+"a"*64,"uid":10001,"rootfs_lectura":True,
      "privilegiado":False,"cap_drop":["ALL"],"publicaciones":[],
      "redes":["app"],"secretos_ref":["DB_REF_LAB"],"healthcheck":True}
CAMPOS=frozenset(BASE)
def revisar(c):
    if set(c)!=CAMPOS:return ["esquema"]
    fallos=[]
    if type(c["imagen"]) is not str or not re.fullmatch(r"lab-app@sha256:[0-9a-f]{64}",c["imagen"]):fallos.append("imagen")
    if type(c["uid"]) is not int or c["uid"]<=0:fallos.append("uid")
    if c["rootfs_lectura"] is not True:fallos.append("rootfs")
    if c["privilegiado"] is not False:fallos.append("privilegios")
    if c["cap_drop"]!=["ALL"]:fallos.append("capabilities")
    if c["publicaciones"]!=[]:fallos.append("publicacion")
    if c["redes"]!=["app"]:fallos.append("redes")
    if c["secretos_ref"]!=["DB_REF_LAB"]:fallos.append("referencias")
    if c["healthcheck"] is not True:fallos.append("salud")
    return fallos
def ejemplo():return {"base":revisar(BASE),"variante":revisar({**BASE,"uid":0,"publicaciones":[8080]})}
if __name__=="__main__":print(ejemplo())
