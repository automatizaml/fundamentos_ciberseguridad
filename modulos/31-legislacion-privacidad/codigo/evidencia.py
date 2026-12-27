"""Evidencia sintética y gates. No realiza firma, autenticación o envíos."""
import hashlib
import json
from privacidad import HOLD, CANDIDATO

def digest(x):
    return hashlib.sha256(x.encode("utf-8")).hexdigest()

def canon(x):
    return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":"))

def cadena(eventos):
    previo="0"*64; filas=[]
    for i,e in enumerate(eventos):
        registro={"n":i,"previo":previo,"evento":e}
        previo=digest(canon(registro))
        filas.append({**registro,"hash":previo})
    return filas,previo

def custodia(eventos, filas, ancla):
    recalculadas, terminal=cadena(eventos)
    return filas==recalculadas and terminal==ancla

def documento(texto, version, actor, manifestacion):
    return CANDIDATO if actor and manifestacion.get("actor")==actor and manifestacion.get("version")==version and manifestacion.get("hash")==digest(texto) and manifestacion.get("intencion") is True and manifestacion.get("fecha") else HOLD

def desafio(desafio, solicitud, consumido, ahora):
    # No OTP ni magic links reales; referencias opacas inventadas.
    return CANDIDATO if (consumido is False and desafio.get("solicitud")==solicitud.get("id")
        and desafio.get("documento")==solicitud.get("documento") and desafio.get("actor")==solicitud.get("actor")
        and desafio.get("verificado") is True and 0<=ahora-desafio["emitido"]<desafio["duracion"]) else HOLD

def lote(revisado, actual, autorizados, intencion):
    if intencion is not True or not revisado or len(set(x["id"] for x in revisado))!=len(revisado): return HOLD
    if len(set(x["id"] for x in actual))!=len(actual): return HOLD
    return CANDIDATO if {x["id"]:x["hash"] for x in revisado}=={x["id"]:x["hash"] for x in actual} and all(x["id"] in autorizados for x in revisado) else HOLD

def dt(evidencia):
    claves={"autorizacion_previa","papel","correo_personal_final","acceso_directo","cobertura","acceso_trabajo","impresion","ratificacion","inalterabilidad"}
    return sorted(k for k in claves if evidencia.get(k) is not True)

def supresion(contactos, retirados):
    salida=set()
    for c in contactos:
        if c.get("revision") is True and c.get("id") and c["id"] not in retirados: salida.add(c["id"])
    # Si hay estado contradictorio de autorización, se bloquea hasta revisión.
    bloqueados={c.get("id") for c in contactos if c.get("revision") is not True}
    return sorted(salida-bloqueados)

def rag(documentos, tenant, rol, finalidad):
    if not tenant or not rol or not finalidad: return []
    return sorted(d["id"] for d in documentos if d.get("tenant")==tenant and rol in d.get("roles",[])
                  and finalidad in d.get("finalidades",[]) and d.get("vigente") is True)

def gate(controles):
    pendientes=sorted(k for k,v in controles.items() if v.get("estado")!="PASA_LOCAL" or not v.get("evidencia"))
    return {"estado":"PENDIENTE" if pendientes or not controles else "REVISIÓN_HUMANA",
            "pendientes":pendientes}
