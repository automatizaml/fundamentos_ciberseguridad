"""Decisión de coordinación de incidente, nunca ejecuta acciones."""
def decide(authorized,scope,evidence,contain,retest):
    if not authorized or not scope:return "ESCALAR"
    if not evidence:return "PRESERVAR_EVIDENCIA"
    if not contain:return "CONTENCION_PENDIENTE"
    return "REVISAR_CIERRE" if retest else "RECUPERACION_PENDIENTE"
def demo():return {"sin_autorizacion":decide(False,True,True,True,True),"preservar":decide(True,True,False,False,False),"no_cerrar":decide(True,True,True,True,False)}
if __name__=="__main__":print(demo())
