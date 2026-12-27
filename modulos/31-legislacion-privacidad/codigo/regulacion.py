"""Rutas y relojes indicativos, únicamente fixtures."""
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
from privacidad import HOLD, CANDIDATO, calendario

def brecha(fecha, riesgo, categorias):
    if calendario(fecha) != "REFORMA_PREVISTA": return "REVISAR_REGIMEN_ACTUAL_Y_SECTOR"
    if riesgo is None: return HOLD
    if riesgo is False: return "DOCUMENTAR_REVISIÓN"
    especiales={"sensible","menor14","obligaciones_economicas_especificas"}
    return "AGENCIA_Y_AFECTADOS_REVISAR" if especiales.intersection(categorias) else "AGENCIA_REVISAR"

def anci_alcance(esencial, oiv):
    if esencial is True and oiv is True: return "ESENCIAL_OIV_DOCUMENTADO"
    if esencial is True and oiv is False: return "ESENCIAL_NO_OIV_DOCUMENTADO"
    if esencial is False and oiv is False: return "EXCLUSION_DOCUMENTADA_REVISAR"
    return HOLD

def significancia(condiciones):
    if any(v is True for v in condiciones.values()): return "SIGNIFICATIVO_CANDIDATO"
    if not condiciones or any(v is not False for v in condiciones.values()): return HOLD
    return "SIN_INDICIO_DOCUMENTADO_REVISAR"

def instante(s):
    d=datetime.fromisoformat(s)
    if d.tzinfo is None: raise ValueError("zona obligatoria")
    return d.astimezone(timezone.utc)

def relojes(conocimiento, alerta, oiv, servicio_afectado, gestion=None):
    k=instante(conocimiento); zona=ZoneInfo("America/Santiago")
    if oiv not in (True,False) or (oiv is True and servicio_afectado not in (True,False)):
        return HOLD
    a=instante(alerta) if alerta else None
    g=instante(gestion) if gestion else None
    if (a and a<k) or (g and g<k): return HOLD
    local=lambda d: d.astimezone(zona).isoformat()
    fecha=lambda d,n: (d.astimezone(zona).date()+timedelta(days=n)).isoformat()
    return {"alerta_limite":local(k+timedelta(hours=3)),
            "actualizacion_limite":local(k+timedelta(hours=24 if oiv and servicio_afectado else 72)),
            "alerta_tardia":a>k+timedelta(hours=3) if a else None,
            "fecha_final_referencia":fecha(a,15) if a else None,
            "fecha_plan_oiv_referencia":fecha(k,7) if oiv else None,
            "fecha_final_tras_gestion_referencia":fecha(g,15) if g else None}

def rutas(anci, significativo, privacidad, contrato):
    salida=[]
    if anci is True and significativo is True: salida.append("CSIRT_REVISAR")
    elif anci is None or (anci is True and significativo is None): salida.append("ANCI_PENDIENTE")
    if privacidad is True: salida.append("PRIVACIDAD_REVISAR_VERSION")
    elif privacidad is None: salida.append("PRIVACIDAD_PENDIENTE")
    if contrato is True: salida.append("CLIENTE_REVISAR")
    elif contrato is None: salida.append("CONTRATO_PENDIENTE")
    return salida

def alcance(activo, accion, fecha, permiso):
    if not permiso.get("vigente") or not permiso.get("dueno"): return HOLD
    return CANDIDATO if activo in permiso.get("activos",[]) and accion in permiso.get("acciones",[]) and permiso["inicio"]<=fecha<=permiso["fin"] else HOLD
