"""Actualización de una propiedad permitida, sin mutar fixture ni aceptar atributos extra."""
from dataclasses import replace
from acceso import obtener,dto
def editar(sujeto,tenant,id,p):
    d=obtener(sujeto,tenant,id,"editar")
    if d is None:return None
    if type(p) is not dict or set(p)!={"titulo"} or not isinstance(p["titulo"],str) or not 1<=len(p["titulo"])<=80:raise ValueError("contrato")
    return dto(replace(d,titulo=p["titulo"]))
def ejemplo():return {"propio":editar("ana","A",1,{"titulo":"Nuevo título"}),"lector":editar("leo","A",1,{"titulo":"Nuevo título"})}
if __name__=="__main__":print(ejemplo())
