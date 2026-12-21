"""Compuerta de liberación: declaraciones sintéticas, sin despliegue."""
REQUERIDOS={"retest","regresion","restore","revision","monitoreo"}
def puerta(controles,artefacto_validado,artefacto_candidato,excepcion=False):
    if set(controles)!=REQUERIDOS:return "INCOMPLETO"
    if not artefacto_validado or artefacto_validado!=artefacto_candidato:return "ARTEFACTO_DISTINTO"
    if excepcion:return "REVISION_HUMANA"
    if any(v=="FALLA" for v in controles.values()):return "DETENER"
    if any(v!="PASA" for v in controles.values()):return "PENDIENTE"
    return "CANDIDATO_A_APROBACION"
def ejemplo():
    c={k:"PASA" for k in REQUERIDOS}
    return [puerta(c,"hash-a","hash-a"),puerta({**c,"restore":"FALLA"},"hash-a","hash-a"),
            puerta(c,"hash-a","hash-b")]
if __name__=="__main__":print(ejemplo())
