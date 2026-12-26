# Plantillas de trabajo (18)

[Índice](../README.md). CSV UTF-8, sólo encabezados. Completar con identificadores ficticios y UTC, no con evidencia sensible. Una fila por entidad o versión según el contrato; no sobrescribir registros históricos. Estas plantillas no son un sistema con autorización, auditoría ni integridad transaccional. Para cada decisión conservar evidencia y responsable; no interpretar celdas vacías como aprobación.

- [inventario](inventario.csv): asset_id, tenant, owner, criticality, platform, expected_source, last_seen, scope, status.
- [raci](raci.csv): activity, responsible, accountable, consulted, informed, backup, scope.
- [sla](sla.csv): priority, ack_target_min, triage_target_min, owner, start, clock_rule, exceptions.
- [cola](cola.csv): alert_id, tenant, priority, created_at, deadline, state, owner, version.
- [caso](caso.csv): case_id, tenant, state, assigned_to, hypothesis, evidence_ids, confidence, next_action, reviewer.
- [evidencia](evidencia.csv): evidence_id, case_id, source, collection_time_utc, hash_sha256, collector, storage_ref, access_scope, limitation.
- [capacidad](capacidad.csv): period, arrivals, processed, backlog, staff_minutes, service_minutes, unknown, assumption.
- [deteccion](deteccion.csv): rule_id, version, hypothesis, data_source, scope, positive_fixture, negative_fixture, owner, review_date.
- [hunting](hunting.csv): hunt_id, hypothesis, tenant, time_window, expected_telemetry, query_ref, result, alternative, limitations.
- [salud-fuentes](salud-fuentes.csv): source_id, scope, last_heartbeat, expected_interval, loss, clock_skew, visibility, owner.
- [inteligencia](inteligencia.csv): report_id, source, publication_date, received_at, confidence, marking, provenance, review.
- [ioc](ioc.csv): indicator_id, type, value, valid_from, valid_until, source, confidence, marking, scope, status.
- [tlp](tlp.csv): object_id, marking, recipient, community, need_to_know, approved_by, decision, reason.
- [vulnerabilidades](vulnerabilidades.csv): asset_id, cve, affected_status, cvss, epss_date, epss_probability, kev_status, exposure, impact, owner, due.
- [propuesta-soar](propuesta-soar.csv): proposal_id, case_id, tenant, action_type, target_ref, approval, expires_at, dependency_review, rollback_ref, state.
- [continuidad](continuidad.csv): service_id, dependency, impact, alternative, rto_target, rpo_target, restore_evidence, owner.
- [evaluacion](evaluacion.csv): criterion, max_points, points, evidence_ref, assessor, comments.
- [gate](gate.csv): check_id, scope, status, evidence_ref, executed_at, version, reviewer, limitation.
