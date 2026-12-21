"""Matriz de operación/recurso; no parser AppArmor ni LSM real."""
PERMISOS={("worker","leer","entrada"),("worker","escribir","resultado"),("api","leer","resultado")}
def permitido(proceso,accion,recurso):return (proceso,accion,recurso) in PERMISOS
def demo():
    return {"leer":permitido("worker","leer","entrada"),
            "escribir_entrada":permitido("worker","escribir","entrada"),
            "secretos":permitido("worker","leer","secreto"),
            "resultado":permitido("worker","escribir","resultado")}
if __name__=="__main__":print(demo())
