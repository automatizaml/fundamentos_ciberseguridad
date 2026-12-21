"""Máquina de estados y control optimista de versión, sin persistencia."""
from permisos import permitido
TRANSICIONES={"enviar":("borrador","revision"),"aprobar":("revision","aprobado"),
              "archivar":("aprobado","archivado")}
def decidir(s,r,accion,esperada,actual):
    if accion not in TRANSICIONES or not permitido(s,r,accion):return 404,None
    if type(esperada) is not int or esperada<1:return 400,None
    if esperada!=actual:return 409,None
    origen,destino=TRANSICIONES[accion]
    if r.estado!=origen:return 409,None
    return 200,destino
def ejemplo():
    from permisos import sujetos,Recurso
    s=sujetos()["BETO"];r=Recurso("D-1","A","ANA","revision")
    return {"vigente":decidir(s,r,"aprobar",2,2),"desactualizada":decidir(s,r,"aprobar",1,2)}
if __name__=="__main__":print(ejemplo())
