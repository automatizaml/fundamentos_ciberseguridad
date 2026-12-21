"""Cierre de casos mediante comparabilidad, no por ausencia de alerta."""
def resolver(antes,despues,revision,nueva,regresiones):
    # Antes y después son observaciones etiquetadas, no acciones de red.
    if not antes or not despues:return "PENDIENTE"
    campos=("caso","contrato","fixture","alcance")
    if any(antes.get(k)!=despues.get(k) or not antes.get(k) for k in campos):return "NO_COMPARABLE"
    if antes.get("revision")!=revision or despues.get("revision")!=nueva or not revision or not nueva or revision==nueva:
        return "NO_COMPARABLE"
    if antes.get("resultado")!="FALLA":return "SIN_FALLA_BASELINE"
    if despues.get("resultado")=="FALLA":return "PERSISTE"
    if despues.get("resultado")!="PASA" or not regresiones:return "PENDIENTE"
    if any(x=="FALLA" for x in regresiones):return "REGRESION"
    if any(x!="PASA" for x in regresiones):return "PENDIENTE"
    if antes.get("procedencia")!="observado" or despues.get("procedencia")!="observado":return "DEMOSTRACION"
    return "VERIFICADO_LAB"
def ejemplo():
    a=dict(caso="C-1",contrato="R-01",fixture="F-1",alcance="lab",revision="v1",resultado="FALLA",procedencia="simulado")
    b={**a,"revision":"v2","resultado":"PASA","procedencia":"observado"}
    return {str(x):resolver(a,b,"v1","v2",x) for x in (["PASA"],["FALLA"],["BLOQUEADO"],[])}
if __name__=="__main__":print(ejemplo())
