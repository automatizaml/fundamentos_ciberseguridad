# 18 plantillas CSV de trabajo

[Índice](../README.md). UTF-8, encabezados sin datos. Completar sólo IDs sintéticos o referencias internas con acceso y autorización; no guardar secretos, PII ni evidencia bruta. No equivalen a base con integridad, autorización o auditoría. Anotar versiones y estados desconocidos, no asumir aprobación.

- [inventario](inventario.csv): asset, tenant, owner, platform, version, source, sensor, expected_heartbeat, scope.
- [conectividad](conectividad.csv): source, destination, protocol, port, purpose, identity, acl, version, owner.
- [contrato-evento](contrato-evento.csv): schema_version, field, type, required, source, trust, minimization, example.
- [fuente](fuente.csv): source, sensor, epoch, tenant, asset, expected_rate, last_seen, visibility, owner.
- [capacidad](capacidad.csv): period, eps, avg_bytes, days, index_factor, replicas, reserve, raw_gb, provisioned_gb.
- [regla](regla.csv): engine, version, rule_id, revision, source, hypothesis, positive, negative, owner, review.
- [decoder](decoder.csv): engine, version, fixture, expected_field, expected_value, observed, result.
- [pcap](pcap.csv): fixture_id, sha256, packets, version, rule_sha256, config_sha256, positive, negative, status.
- [eve](eve.csv): sensor, epoch, flow_id, event_type, rule_sid, rev, timestamp, tenant, binding_ref.
- [correlacion](correlacion.csv): case_id, tenant, host_id, network_id, binding, window, evidence, alternative, status.
- [roles](roles.csv): identity, tenant, role, operation, expected, observed, result, reviewer.
- [privacidad](privacidad.csv): source, field, classification, required, redaction, retention, owner, assessment.
- [retencion](retencion.csv): data_class, retention_days, hold, snapshot_ref, approval, disposition, review.
- [health](health.csv): sensor, epoch, period, heartbeat, lag_p95, processed, dropped, rejected, unknown, status.
- [backup](backup.csv): component, scope, version, backup_ref, restore_dest, rpo_target, rto_target, observed, status.
- [cambio](cambio.csv): change_id, rule_revision, owner, positive, negative, approval, rollback, decision.
- [gate](gate.csv): id, scope, version, status, evidence, owner, reviewer, limitation.
- [caso](caso.csv): case_id, tenant, rule_version, hypothesis, source_refs, confidence, severity, owner, next_action.
