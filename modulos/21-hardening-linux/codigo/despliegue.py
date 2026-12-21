"""Gate de cambio: plan, consola, revisión, copia, verificación, rollback."""
def decidir(autorizado,consola,backup,validacion,canario,retest):
    if not autorizado:return "SIN_AUTORIZACION"
    if not all((consola,backup,validacion)):return "BLOQUEADO"
    if not canario:return "REQUIERE_CANARIO"
    if not retest:return "REVERTIR_SEGUN_PLAN"
    return "ACEPTACION_PENDIENTE_REVISION"
def demo():
    return {"sin_consola":decidir(True,False,True,True,True,True),"sin_retest":decidir(True,True,True,True,True,False),
            "completo":decidir(True,True,True,True,True,True)}
if __name__=="__main__":print(demo())
