"""Modelo de evidencia de actualización; versiones y avisos ficticios."""
def estado(instalado,corregido,reinicio,retest):
    if not corregido:return "PENDIENTE"
    if not instalado:return "APLICAR_EN_VENTANA"
    if reinicio:return "REINICIO_PENDIENTE"
    return "VERIFICADO_LOCAL" if retest else "RETEST_PENDIENTE"
def demo():
    return {"sin_aviso":estado(True,False,False,False),"faltante":estado(False,True,False,False),
            "reinicio":estado(True,True,True,False),"retest":estado(True,True,False,False),
            "cerrado":estado(True,True,False,True)}
if __name__=="__main__":print(demo())
