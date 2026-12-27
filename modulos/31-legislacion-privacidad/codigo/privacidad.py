"""Modelos cerrados de aula, no motores jurídicos. Python 3.10+."""
from datetime import date, timedelta
import sqlite3
import hashlib
import hmac

CANDIDATO = "CANDIDATO_A_REVISIÓN"
HOLD = "HOLD"
REFORMA = date(2027, 10, 15)

def calendario(fecha):
    return "REFORMA_PREVISTA" if date.fromisoformat(fecha) >= REFORMA else "RÉGIMEN_ACTUAL"

def aplicabilidad(hechos):
    # No inferir exclusión de datos faltantes.
    return {k: ("REVISAR" if v is None else "CANDIDATA" if v is True else "NO_INDICIO_DOCUMENTADO")
            for k, v in hechos.items()}

def clasificacion(campos):
    mapa = {"id_sintetico": "PERSONAL", "correo": "PERSONAL", "remuneracion": "PERSONAL_REVISAR",
            "salud": "SENSIBLE", "biometria": "ESPECIAL_REVISAR", "total_publico": "NO_PERSONAL_EN_FIXTURE"}
    return {f: mapa.get(f, "REVISAR") for f in campos}

def roles(instrucciones, finalidad, rol):
    return CANDIDATO if rol == "encargado" and finalidad in instrucciones else HOLD

def licitud(fecha, base, articulo, justificacion, sensible, revision):
    permitidas = {"ley", "consentimiento"}
    if calendario(fecha) == "REFORMA_PREVISTA":
        permitidas |= {"contrato", "interes_legitimo", "obligacion_legal"}
    return CANDIDATO if base in permitidas and articulo and justificacion and (not sensible or revision is True) else HOLD

def consentimiento(eventos, tenant, finalidad, version):
    estado = False
    for e in eventos:   # orden de registro del fixture, nunca de reloj cliente
        if (e["tenant"], e["finalidad"], e["version"]) == (tenant, finalidad, version):
            estado = e["accion"] == "grant"
    return estado

def minimizacion(finalidad, campos):
    permitidos = {"entrega": {"documento", "destino", "tenant"}, "estado": {"documento", "estado"}}
    return CANDIDATO if finalidad in permitidos and set(campos) <= permitidos[finalidad] else HOLD

def derechos_plazos(fecha, prorroga=False):
    d = date.fromisoformat(fecha)
    if d < REFORMA:
        return {"regimen": "actual", "objetivo_interno": (d+timedelta(days=1)).isoformat(),
                "regla": "ART16_REVISAR_DOS_HABILES_SIN_PRONUNCIAMIENTO"}
    # Fecha indicativa, no decisión de cómputo ni causal de prórroga.
    return {"regimen": "futuro", "fecha_referencia": (d+timedelta(days=60 if prorroga else 30)).isoformat(),
            "regla": "PRORROGA_REQUIERE_JUSTIFICACION" if prorroga else "PRONUNCIAMIENTO"}

def exportacion(tenant, sujeto, identidad, campos):
    columnas = {"id", "estado"}
    if identidad is not True or not tenant or not sujeto or not campos or not set(campos) <= columnas:
        return HOLD
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE d(tenant TEXT,sujeto TEXT,id TEXT,estado TEXT,privado TEXT)")
        db.executemany("INSERT INTO d VALUES(?,?,?,?,?)", [
            ("A","S1","D-A","listo","NO_EXPORTAR"), ("B","S1","D-B","pendiente","NO_EXPORTAR"),
            ("A","S2","D-C","listo","NO_EXPORTAR")])
        # Sólo nombres de columnas de lista cerrada; valores parametrizados.
        return [dict(zip(campos,r)) for r in db.execute(
            "SELECT "+",".join(campos)+" FROM d WHERE tenant=? AND sujeto=? ORDER BY id",(tenant,sujeto))]
def workflow(anterior, nuevo, dueno, evidencia):
    transiciones = {"recibida":{"verificacion"}, "verificacion":{"analisis"}, "analisis":{"respuesta"}, "respuesta":{"cerrada"}}
    return CANDIDATO if dueno and nuevo in transiciones.get(anterior,set()) and (nuevo!="cerrada" or evidencia) else HOLD

def retencion(fecha, vence, hold, fundamento, revision):
    if hold is True: return "CONSERVAR_RESTRINGIDO"
    if hold is not False or not fundamento or revision is not True or not vence: return HOLD
    return "ELIMINAR_CANDIDATO" if date.fromisoformat(fecha) >= date.fromisoformat(vence) else "CONSERVAR"

def restore_privacidad(suprimidos):
    with sqlite3.connect(":memory:") as origen, sqlite3.connect(":memory:") as snapshot, sqlite3.connect(":memory:") as restore:
        origen.execute("CREATE TABLE d(tenant TEXT,id TEXT,PRIMARY KEY(tenant,id))")
        origen.executemany("INSERT INTO d VALUES(?,?)",[("A","D1"),("B","D1"),("A","D2")])
        origen.commit()
        origen.backup(snapshot)
        snapshot.backup(restore)
        antes = restore.execute("SELECT count(*) FROM d").fetchone()[0]
        with restore:
            restore.executemany("DELETE FROM d WHERE tenant=? AND id=?",suprimidos)
        return {"antes":antes,"despues":[list(r) for r in restore.execute("SELECT tenant,id FROM d ORDER BY tenant,id")]}

def impacto(disparadores):
    if any(v is True for v in disparadores.values()): return "EIPD_CANDIDATA"
    if any(v is not False for v in disparadores.values()) or not disparadores: return HOLD
    return "SIN_DISPARADOR_DOCUMENTADO_REVISAR"

def privacidad_defecto(config):
    requisitos={"compartir":False,"telemetria_extra":False,"exportacion":False,"rol_minimo":True}
    return CANDIDATO if set(config)==set(requisitos) and all(config[k] is v for k,v in requisitos.items()) else HOLD

def acceso(tenant, objeto, rol):
    if rol not in {"lector","gestor"} or not tenant or not objeto: return HOLD
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE docs(tenant TEXT,id TEXT)")
        db.executemany("INSERT INTO docs VALUES(?,?)",[("A","DOC-A"),("B","DOC-B")])
        return CANDIDATO if db.execute("SELECT 1 FROM docs WHERE tenant=? AND id=?",(tenant,objeto)).fetchone() else HOLD

def seudonimo(tenant, sujeto, llave_fixture):
    # Solo llave pública inventada; NO secreto real ni RUT.
    if not tenant or not sujeto or not llave_fixture: return HOLD
    mensaje = (str(len(tenant))+":"+tenant+sujeto).encode()
    return hmac.new(llave_fixture.encode(), mensaje, hashlib.sha256).hexdigest()

def logs(evento):
    permitidos = {"tipo","correlacion","resultado"}
    # Escalares de vocabulario sintético; no aceptar estructuras o texto libre.
    salida={}
    for k in permitidos:
        v=evento.get(k)
        if k=="tipo" and v in ("firma","acceso","restore"): salida[k]=v
        if k=="resultado" and v in ("ok","deny","error"): salida[k]=v
        if k=="correlacion" and isinstance(v,str) and v.startswith("LAB-") and v[4:].isdigit(): salida[k]=v
    return salida

def agregacion(filas, umbral):
    if umbral < 2: raise ValueError("umbral de aula >= 2")
    grupos={}
    for grupo, valor in filas: grupos.setdefault(grupo,[]).append(valor)
    return {g: {"n":len(v),"media":sum(v)/len(v)} if len(v)>=umbral else {"suprimido":True}
            for g,v in grupos.items()}

def contrato(campos):
    requeridos={"finalidad","instrucciones","duracion","seguridad","subencargados","derechos","incidentes","salida","evidencia"}
    return sorted(k for k in requeridos if not campos.get(k))

def transferencia(destinos):
    return CANDIDATO if destinos and all(d.get("pais") and d.get("rol") and d.get("mecanismo_revisado") is True
                                          for d in destinos) else HOLD
