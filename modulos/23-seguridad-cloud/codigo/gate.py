"""Integra verificaciones locales, mantiene pendientes cloud; no accede cuentas."""
import importlib
def demo():
    checks={
    "responsabilidad":("responsabilidad",lambda x:x["guest_vps"]=="cliente"),
    "inventario":("inventario",lambda x:not x["base"] and bool(x["sin_db"])),
    "guardrails":("guardrails",lambda x:x["read"] and not x["deny"]),
    "iam":("iam",lambda x:x["allow"]=="ALLOW" and x["deny"]=="EXPLICIT_DENY"),
    "delegacion":("delegacion",lambda x:x["vigente"] and not x["vencida"]),
    "federacion":("federacion",lambda x:x["vigente"] and not x["alterado"]),
    "admin":("acceso_admin",lambda x:x["vencido"]=="DENY"),
    "cidr":("cidr",lambda x:x["validas"] and not x["solapadas"]),
    "rutas":("rutas",lambda x:x["db"]=="private"),
    "firewall":("firewall",lambda x:x["acl_allow"] and not x["acl_deny"] and x["return"]),
    "flujos":("flujos",lambda x:not x["db_externa"] and bool(x["drift"]["sobran"])),
    "metadata":("metadatos",lambda x:x["agent"] and not x["app"]),
    "egreso":("egreso",lambda x:x["storage"] and not x["sin_tls"]),
    "objeto":("objetos",lambda x:x["a"] and not x["cruce"]),
    "enlace":("enlace",lambda x:x["valid"] and not x["expired"]),
    "sobre":("envelope",lambda x:all(x.values())),
    "llaves":("llaves",lambda x:x["app"] and not x["admin_decrypt"]),
    "rotacion":("rotacion",lambda x:x["secuencia"][-1]=="revoked"),
    "retencion":("retencion",lambda x:not x["antes"] and not x["hold"]),
    "datos":("datos",lambda x:x["permitido"] and not x["backup_fuera"]),
    "audit":("audit",lambda x:x["ok"] and not x["truncado"]),
    "postura":("postura",lambda x:x["db_publica"]=="REVISAR" and x["backup_restore"]=="NO_OBSERVADO"),
    "plan":("plan",lambda x:not x["bueno"] and bool(x["bloquear"])),
    "drift":("drift",lambda x:x["changed"]==["db.public"]),
    "state":("state",lambda x:x["ok"] and x["stale"]),
    "disponibilidad":("disponibilidad",lambda x:x["minutos_30d_999"]==43.2),
    "failover":("failover",lambda x:x["replica"]=="r2" and x["sin_fence"] is None),
    "continuidad":("continuidad",lambda x:x["rpo_ok"] and x["rto_ok"]),
    "restore":("restore",lambda x:x["coherente"] and x["distinto_origen"] and not x["documento_alterado"]),
    "presupuesto":("presupuesto",lambda x:x["alerta"]=="ALERTA"),
    "incidente":("incidente",lambda x:x["no_cerrar"]=="RECUPERACION_PENDIENTE")}
    res={k:"PASA_LOCAL" if f(importlib.import_module(m).demo()) else "FALLA" for k,(m,f) in checks.items()}
    pending="cuenta cloud_iam federation_sts mfa_real org_policy role_instance provider_firewall route_actual private_endpoint vpn_actual metadata_actual object_storage signed_url kms_actual secret_store object_lock data_residency cloud_audit cspm terraform_cli remote_state multi_az dr_restore failover_real incident_real costos_reales".split()
    res.update({k:"NO_EJECUTADO" for k in pending})
    return {"local":sum(v=="PASA_LOCAL" for v in res.values()),"total":len(res),"checks":res,"gate":"PENDIENTE"}
if __name__=="__main__":print(demo())
