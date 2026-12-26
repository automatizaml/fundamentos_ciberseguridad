# Anexo F — Ocho talleres integradores resueltos

[Índice](../README.md). Todos los eventos, identidades y activos son ficticios; no consultar servidores ni ejecutar respuesta real. Resolver primero y comparar.

## 1. Diseño SOC y nivel de servicio

Tienes dos aplicaciones SaaS y un ERP ficticios, una persona responsable 8h y soporte externo contratado sólo en horario acordado. Llega 9,12,7 casos por tres ventanas, capacidad 8, pendiente10. Ejecuta backlog.py:11,15,14. No prometer 24x7. Define RACI: analista triage, owner app continuidad, supervisor aprobación, custodio evidencia; suplente y canal alternativo. Caso T0=0,Td12,Ta17,Tc42: MTTD episodio12, ack5, contención30 desde detección. Documentar unknown y p95. Si cola crece, priorizar dedup por episodio y reglas útiles, no bajar severidad artificial.

## 2. Triage y workflow

Caso hipotético de policy no aprobada: impacto4, confianza2, criticidad4, exposición3 y señal activa. Score=12+4+8+3+4=31, P1. La prioridad ordena atención, no prueba incidente. casos.py rechaza NEW→CLOSED y cierre sin review. Asignación SQLite: urgente antes de low, dos conexiones reclaman distintos casos. Una evidencia contradictoria ticket válido cambia hipótesis; hipotesis.py REVIEW_CONTRADICTION. Escala revisión de bajo impacto, no modifica permisos. Cierra sólo con evidencia y review, reabre si aparece discrepancia.

## 3. EDR y calidad de la fuente

Tres procesos ficticios PID10→11→10 con refs p1→p2→p3 y boot b1. PID reuse demuestra que PID solo no es clave. Elimina padre: cadena incompleta. Normalizar perfil Windows/Linux produce mismo contrato de ejemplo, provider distinto se rechaza. Sensor heartbeat99 y probe80 en now100 límite10 es BLIND; policy v1 en vez de v2 drift. Cobertura sin negativo UNTESTED aunque agente verde. Diseña matriz por host/OS/fuente/owner y pruebas, no instala ni ejecuta sensor.

## 4. XDR/hunting y privacidad

Une identidad y API por tenant/session/actor, fuentes diferentes dentro 300s. Misma IP/hora pero tenant distinto ⇒ no correlación. SQLite hunting tenant-a devuelve dos grupos, tenant-b otros, consulta desconocido vacía no prueba ausencia amenaza. Agrupacion.py dedup replay, conflicto de ID distinto payload requiere revisión. Explica que dos reglas sobre mismo evento no dos corroboraciones. Usa sólo campos mínimos, no documentos/prompts ni logs de producción. KQL artefacto no ejecutado; el motor SQL de fixture sí.

## 5. Intel CTI y distribución

PIR: ¿qué señales defensivas útiles para autorización de API? Indicador dominio lab.example válido [10,100), match50, expired100, revoked no. Fuente secundaria lead; una fuente primaria y corroborada da CORROBORATED, no certeza. STIX perfil del hash de documento ficticio y TAXII páginas simuladas: dos versiones deduplicadas. Intelstore latest v2 revoked domina v1. TLP:AMBER caso clientes con need-to-know, AMBER+STRICT no cliente; GREEN no público. TLP no sustituye privacidad. No transferir información, no consultar dominio real.

## 6. Priorización y retrohunt

Tres vulnerabilidades inventadas: afectada/expuesta/KEV sí CVSS6 EPSS.02 ⇒ URGENT_REVIEW; otra CVSS10 afectación desconocida ⇒ VERIFY_INVENTORY; crítica afectada no expuesta CVSS9 ⇒ HIGH_REVIEW. Modelos, no CVE reales ni plazos. Corroborar advisory y versión; planificar cambio autorizado, rollback y retest M15/23. Ventana retrospectiva [10,20) incluye t10 y t15, no t20. Preserva versión de intel usada históricamente. Match de IOC no bloquea automáticamente.

## 7. Respuesta humana y SOAR

Owner de ERP considera propuesta que afectaría api→db. segmentacion.py identifica dependencia requerida, decision.py ESCALATE_CONTINUITY para crítico sin continuidad. Planner dry-run requiere scope, aprobador distinto, expiry, owner y rollback; replay DUPLICATE; estado PROPOSED CAS versión1→APPROVED v2, repetición stale. No ejecuta nada. Revisión de evidencia hash local, custodia independiente y disponibilidad. Sólo una propuesta con criterio de acción/stop y retest; si falta aprobación, no promover. M27 trata procedimientos en mayor profundidad.

## 8. Tabletop SaaS

Tarjetas: señal inesperada permitida de tenant-a; expected_deny benigno; canario ausente; evidencia ticket contradictoria; propuesta de intervención; necesidad de recuperación. Roles indicados en taller1. fixture_replay marca sólo evento a. Matriz TP1 FP1 TN1 FN1 unknown1 ⇒ precision.5 recall.5. Tratar Unknown sin asumir falso; calidad y tiempos por episodio. Gate 31/64 local y 33 pendientes: PENDIENTE. Entregar expediente con timeline sintética, decisión revisada, evidencia, dudas y plan de mejora, sin incidente real ni acción.

Rúbrica por taller: 25% precisión técnica, 25% evidencia local, 25% negativos y límites, 25% decisión y responsables. Si falta scope/permiso/datos ficticios detener.
