"""Gate de evidencia local; jamás confundir con habilitación de producción."""
import importlib
CHECKS={
"evento":lambda x:x["latencia_seg"]==2,"reloj":lambda x:x["orden"]=="INDETERMINADO",
"syslog":lambda x:x["severity"]==2,"redaccion":lambda x:x["cruce_distinto"],
"rotacion":lambda x:x["viejo"]=="evt-2" and x["inode_nuevo"],"spool":lambda x:x["full"]=="FULL" and len(x["restante"])==1,
"dedup":lambda x:x==["NEW","DUPLICATE","CONFLICT","NEW"],"integridad":lambda x:x["intacto"] and not x["truncado"],
"fim":lambda x:x["cambiados"]==["config.txt","policy.txt"],"nginx":lambda x:x["class"]=="5xx",
"db":lambda x:x["reset"]["status"]=="RESET","windows":lambda x:x["kind"]=="logon_failure",
"proc":lambda x:all(x.values()),"counter":lambda x:x["resets"]==1,"histograma":lambda x:x["p80"]==.2,
"exposicion":lambda x:x["samples"]["error"]==3,"cardinalidad":lambda x:x["bounded"]==1 and x["unbounded"]==100,
"slo":lambda x:x["alerta"]=="FIRING" and x["no_data"]=="UNKNOWN","alerta":lambda x:x[2]=="FIRING" and x[3]=="NO_DATA",
"agrupacion":lambda x:x["suppressed"]==["2"],"ventana":lambda x:"LATE" in x["status"],
"consulta":lambda x:len(x["a"])==2 and not x["b"],"trazas":lambda x:x["duration_ms"]==120,
"auth":lambda x:len(x["alerts"])==1 and not x["few"],"sigma":lambda x:x["yes"] and not x["no"],
"flujo":lambda x:x[1]["status"]=="REVIEW","calidad":lambda x:x["missing"]==2,
"capacidad":lambda x:x["raw_gb"]==129.6,"watchdog":lambda x:x["pipeline"]=="PIPELINE_STALE",
"evaluacion":lambda x:x["precision"]==.5,"pipeline":lambda x:x["queued"]==2 and x["minimized"]}
PENDING="clock_sync journald rsyslog_tls auditd windows_events docker_logs nginx_real postgres_real agent_buffer prometheus_scrape promql_engine prometheus_rules exporter_node exporter_blackbox alertmanager grafana loki alloy otel tempo wazuh sigma_backend ids_network multi_tenant_auth retention log_integrity backup_restore tls_delivery notification end_to_end cost_capacity incident_drill".split()
def demo():
    result={k:"PASA_LOCAL" if f(importlib.import_module(k).demo()) else "FALLA" for k,f in CHECKS.items()}
    result.update({k:"NO_EJECUTADO" for k in PENDING})
    return {"local":sum(v=="PASA_LOCAL" for v in result.values()),"total":len(result),"checks":result,"gate":"PENDIENTE"}
if __name__=="__main__":print(demo())
