"""Matriz de delegación de operación, NO interpreta sudoers ni ejecuta sudo."""
ROLES={"operador":{("estado","api-aula"),("reinicio_aprobado","api-aula")},"lector":{("estado","api-aula")}}
def permite(rol,accion,servicio,aprobado):
    return (accion,servicio) in ROLES.get(rol,set()) and (accion!="reinicio_aprobado" or aprobado)
def demo():
    return {"estado":permite("lector","estado","api-aula",False),
            "lector_reinicio":permite("lector","reinicio_aprobado","api-aula",True),
            "sin_aprobacion":permite("operador","reinicio_aprobado","api-aula",False),
            "aprobado":permite("operador","reinicio_aprobado","api-aula",True),
            "otro":permite("operador","estado","db-aula",False)}
if __name__=="__main__":print(demo())
