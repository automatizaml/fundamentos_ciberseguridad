"""Presupuesto y respuesta de un adaptador de egreso simulado, sin red."""
def aceptar(status,tipo,cantidad,ms,saltos):
    ns=(status,cantidad,ms,saltos)
    if any(type(x) is not int for x in ns):return False
    return status==200 and tipo=="application/json" and 0<=cantidad<=4096 and 0<=ms<=1500 and saltos==0
def ejemplo():return {"ok":aceptar(200,"application/json",400,50,0),"redirect":aceptar(302,"application/json",20,50,1),"grande":aceptar(200,"application/json",4097,50,0)}
if __name__=="__main__":print(ejemplo())
