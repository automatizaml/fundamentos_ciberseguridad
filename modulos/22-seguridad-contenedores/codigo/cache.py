"""Modelo de clave de caché por padre, operación e inputs con tipos cerrados."""
from oci import digest,serial
def key(parent,instruction,inputs,platform):
    return digest(serial({"parent":parent,"instruction":instruction,"inputs":inputs,"platform":platform}))
def demo():
    a=key("base","COPY",{"src":"a"},"linux/amd64")
    return {"igual":a==key("base","COPY",{"src":"a"},"linux/amd64"),"cambio_codigo":a!=key("base","COPY",{"src":"b"},"linux/amd64"),"otra_plataforma":a!=key("base","COPY",{"src":"a"},"linux/arm64")}
if __name__=="__main__":print(demo())
