"""Gate local/staging: no atribuye aprobación de plataforma."""
import casos,prioridad,cola,sla,cobertura,sensor,procesos,normalizar,hashes,baseline,hunting,correlacion,agrupacion,hipotesis,indicadores,tlp,cti,stix,taxii,intelstore,vuln,tiempo,evidencia,decision,soar,acciones,segmentacion,privacidad,fixture_replay,medicion,backlog
CHECKS=[
("workflow",lambda:casos.demo()["closed"]=="CLOSED" and casos.demo()["missing"]=="REVIEW_REQUIRED"),
("priority",lambda:prioridad.demo()["critical"]["queue"]=="P1"),
("queue",lambda:cola.demo()["first"]=="urgent"),
("sla",lambda:sla.demo()["p95"]==50),
("coverage",lambda:cobertura.demo()["blind"]=="NO_TELEMETRY"),
("sensor",lambda:sensor.demo()["blind"]=="BLIND"),
("process",lambda:procesos.demo()["lineage"]["complete"]),
("normalize",lambda:normalizar.demo()["equal_profile"]),
("hash",lambda:hashes.demo()["changed"]=="REVIEW_BYTES"),
("baseline",lambda:baseline.demo()["changed"]==["api"]),
("hunt",lambda:not hunting.demo()["missing"]),
("correlation",lambda:correlacion.demo()["correlated"] and not correlacion.demo()["other_tenant"]),
("group",lambda:len(agrupacion.demo())==2),
("hypothesis",lambda:hipotesis.demo()["conflict"]=="REVIEW_CONTRADICTION"),
("ioc",lambda:indicadores.demo()["match"] and not indicadores.demo()["expired"]),
("tlp",lambda:tlp.demo()["amber"] and not tlp.demo()["strict"]),
("cti",lambda:cti.demo()["stale"]=="STALE"),
("stix",lambda:len(stix.demo()["accepted"])==64),
("taxii",lambda:taxii.demo()["versions"]==2),
("intelstore",lambda:intelstore.demo()["active"]==["b"]),
("vuln",lambda:vuln.demo()["kev"]=="URGENT_REVIEW"),
("time",lambda:tiempo.demo()["selected"]==["edge","in"]),
("evidence",lambda:evidencia.demo()["intact"] and not evidencia.demo()["changed"]),
("decision",lambda:decision.demo()["approved"]=="PROPOSAL_ONLY"),
("soar",lambda:soar.demo()["replay"]=="DUPLICATE"),
("ledger",lambda:acciones.demo()["steps"][1]=="STALE"),
("dependencies",lambda:segmentacion.demo()["bad"]["status"]=="REVIEW_DEPENDENCIES"),
("privacy",lambda:privacidad.demo()["document_excluded"]),
("replay",lambda:fixture_replay.demo()["a"]==["a"]),
("metrics",lambda:medicion.demo()["unknown"]==1),
("backlog",lambda:backlog.demo()["recovery"][-1]==0)]
PENDING="soc_oncall escalation dr_case channel_delivery policy_access inventory_real edr_agent process_telemetry network_telemetry tamper_protection platform_isolation policy_rollback xdr_incident hunting_kql osquery sysmon wazuh_sensor yara_engine sigma_backend stix_validator taxii_endpoint misp opencti feed_kev feed_epss tlp_real sharing_contract endpoint_evidence evidence_chain tenant_scope response_approval soar_engine restore_test".split()
def demo():
    checks={k:"PASA_LOCAL" if f() else "FALLA" for k,f in CHECKS}
    checks.update({k:"NO_EJECUTADO" for k in PENDING})
    return {"local":sum(v=="PASA_LOCAL" for v in checks.values()),"total":len(checks),"gate":"PENDIENTE","checks":checks}
if __name__=="__main__":print(demo())
