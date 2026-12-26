# Módulo 26 — SIEM, IDS/IPS, Wazuh y Suricata

**Parte VII · Operaciones defensivas · Versión 0.26 · Disponible para revisión**

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Anterior: módulo 25](../25-soc-edr-inteligencia/README.md)

## Propósito

Construir una visión de extremo a extremo de las plataformas de detección de seguridad: tecnologías, mecanismos internos, administración, calidad de datos, reglas, visibilidad, consultas, seguridad de la propia plataforma y continuidad. Vincular herramientas open source con los servicios SaaS, VPS y gestión documental que desarrolla AutomatizaML. La meta no es sólo instalar software, sino poder interpretar, verificar y operar capacidades de seguridad sin confundir alertas con incidentes.

**Prerequisitos:** 05–08 redes, 15 vulnerabilidades, 17–20 seguridad apps, 21–25 infraestructura, observabilidad y SOC. Python y SQL básico. Las prácticas locales no requieren licencias ni plataforma; las guías nativas son de staging aislado propio, **no ejecutadas**. Sintaxis de referencia Wazuh 4.14 y Suricata 8.0.7, explícitamente versionada; Wazuh current 5.x usa arquitectura diferente, revisar release mantenida/compatibilidad antes de implementar.

## Objetivos medibles

- Diseñar SIEM con flujo de datos/control/gestión, fuentes, contrato, identidad y salud.
- Calcular EPS, almacenamiento, capacidad de colas y backlog, y definir políticas de retención y restore.
- Comprender OpenSearch (mappings, shards, refresh, bulk, Query DSL, RBAC/DLS) sin confundir modelos con el motor.
- Explicar componentes, puertos, agentes, decoders, reglas, FIM, SCA y pipeline Wazuh; diseñar test nativo positivo/negativo.
- Diferenciar IDS/IPS, ubicar sensor Suricata, interpretar PCAP, EVE, flow_id, thresholds, reglas y pérdida; construir PCAP propio offline.
- Integrar señales de red, host y aplicación con binding, ventana y ámbito correcto; comparar hipótesis y preservar referencias.
- Diseñar pruebas de aislamiento, privacidad, restauración y gates de incorporación al entorno de VPS de AutomatizaML.

## Ruta de implementación para el estudiante

1. Primero teoría 01–13: pipeline, índices y datos.
2. Después 14–24 y [guía Wazuh](anexos/J-guia-wazuh.md).
3. Luego 25–34 y [guía Suricata](anexos/K-guia-suricata.md), desde PCAP propio a EVE.
4. 35–39 y [guía indexer](anexos/L-guia-indexer.md), integración, privacidad y calidad.
5. 40–44, casos Firmatraza, Deepquery, Odoo y arquitectura VPS. [Plan de adopción](anexos/M-plan-vps.md).

## Lecciones

1. [SIEM: de la telemetría a la decisión](01-siem.md)
2. [Pipeline: datos, control y gestión](02-arquitectura.md)
3. [SIEM mínimo viable para una pyme tecnológica](03-estrategia.md)
4. [Contrato de eventos, identidad y procedencia](04-contrato.md)
5. [JSONL, decodificación, backpressure y rechazos](05-ingesta.md)
6. [Tiempo de evento, recepción y ventanas](06-tiempo.md)
7. [Idempotencia, persistencia y conflictos](07-deduplicacion.md)
8. [Capacidad, fallos en cascada y recuperación](08-colas.md)
9. [EPS, almacenamiento, réplicas y recursos VPS](09-dimensionamiento.md)
10. [OpenSearch: índices, shards, segmentos y mapping](10-indices.md)
11. [Query DSL: filtros, agregaciones y resultados incompletos](11-query.md)
12. [Bulk API: respuestas parciales, retries y checkpoints](12-bulk.md)
13. [Retención, rollover, snapshots y restauración](13-retencion.md)
14. [Wazuh: componentes, versiones y puertos](14-wazuh.md)
15. [Agentes: inscripción, grupos y ciclo de vida](15-enrollment.md)
16. [Recolectar JSONL, journald y logs sin secretos](16-logcollector.md)
17. [Decoders, predecodificación, JSON y campos dinámicos](17-decoders.md)
18. [Reglas: ID, level, fields, encadenamiento](18-reglas-wazuh.md)
19. [Correlación temporal y same_field](19-frecuencia.md)
20. [Probar reglas sin contaminar producción](20-logtest.md)
21. [FIM: baseline, hash y atribución](21-fim.md)
22. [Inventario, SCA y vulnerabilidades](22-inventario.md)
23. [Del manager al indexer: transporte y checkpoints](23-transporte.md)
24. [Dashboards de investigación y salud](24-dashboard.md)
25. [IDS, IPS, NIDS y HIDS: función y riesgo](25-ids-ips.md)
26. [Sensor: TLS, NAT, reverse proxy y contenedores](26-topologia-red.md)
27. [Suricata: capture, decode, stream, app-layer, detect](27-suricata-pipeline.md)
28. [PCAP: representación binaria y reproducibilidad](28-pcap.md)
29. [Firmas: header, content, buffers, SID/rev](29-reglas-suricata.md)
30. [Threshold y suppression: efecto y límites](30-threshold.md)
31. [EVE JSON: event_type, flow_id y contexto](31-eve.md)
32. [5-tupla, sentidos, NAT y correlación entre sensores](32-flujos.md)
33. [Pérdida de paquetes, contadores y rendimiento](33-perdidas.md)
34. [Rulesets: actualización y gobierno de cambios](34-rulesets.md)
35. [Suricata → Wazuh → indexer: dos motores](35-integracion.md)
36. [Correlación host, red y aplicación: causalidad](36-correlacion.md)
37. [Proteger SIEM: RBAC, DLS, TLS y multitenant](37-rbac.md)
38. [Minimización, residencia y evidencia](38-privacidad.md)
39. [Precisión, recall y sesgo de cobertura](39-metricas.md)
40. [Caso Firmatraza: firma y autenticación móvil](40-firmatraza.md)
41. [Caso Deepquery: RAG y agentes IA sin volcar contenido](41-deepquery.md)
42. [Caso Odoo: ERP, PostgreSQL y backups](42-odoo.md)
43. [Arquitectura recomendada independiente y privada](43-arquitectura-vps.md)
44. [Proyecto integrador: aprobar mediante evidencias](44-proyecto.md)

## Laboratorios

33 mecanismos Python originales, 2 orquestadores complementarios (demo/gate), ejemplos de ejecución con salidas observadas, pruebas positivas y negativas, ejercicios de modificación y límites. Desde raíz del módulo, Python 3.12.16 probado. Sin red, captura, motores, agentes o servicios externos; PCAP se fabrica offline.

1. [Contrato de identidad y procedencia](laboratorios/01-eventos.md)
2. [Parser JSONL acotado](laboratorios/02-ingesta.md)
3. [SQLite, dedup y consultas parametrizadas](laboratorios/03-almacen.md)
4. [Capacidad de buffer y pérdida](laboratorios/04-cola.md)
5. [EPS y dimensionamiento](laboratorios/05-capacidad.md)
6. [Tardanza y reloj](laboratorios/06-tiempo.md)
7. [Mapping cerrado](laboratorios/07-mapping.md)
8. [Disposición con hold](laboratorios/08-retencion.md)
9. [Texto al esquema fijo](laboratorios/09-decodificador.md)
10. [Evaluador atómico de perfil](laboratorios/10-reglas.md)
11. [Frecuencia por identidad y ventana](laboratorios/11-ventanas.md)
12. [Baseline FIM de bytes propios](laboratorios/12-fim.md)
13. [Heartbeat y degradación](laboratorios/13-salud.md)
14. [Construir/verificar PCAP inocuo](laboratorios/14-pcap_aula.md)
15. [Proyección de EVE](laboratorios/15-eve.md)
16. [Clave bidireccional de tupla](laboratorios/16-flujo.md)
17. [Marcador positivo y control](laboratorios/17-firma.md)
18. [Ventana fija para aviso](laboratorios/18-threshold.md)
19. [Delta y ratio de pérdida](laboratorios/19-perdidas.md)
20. [Matriz hipótesis/fuente](laboratorios/20-cobertura.md)
21. [Asociación host y red](laboratorios/21-correlacion.md)
22. [Control de alcance de consulta](laboratorios/22-acceso.md)
23. [Allowlist de proyección](laboratorios/23-privacidad.md)
24. [Matriz TP FP TN FN Unknown](laboratorios/24-medicion.md)
25. [Checkpoint y reanudación](laboratorios/25-replay.md)
26. [Backup y restauración SQLite](laboratorios/26-snapshot.md)
27. [Decisión tabletop IPS](laboratorios/27-ips.md)
28. [Gate de cambio de regla](laboratorios/28-release.md)
29. [Agrupar sin perder referencias](laboratorios/29-alertas.md)
30. [Inventario SCA: tres estados](laboratorios/30-controles.md)
31. [Matriz de conectividad](laboratorios/31-topologia.md)
32. [Estados parciales de bulk](laboratorios/32-bulk.md)
33. [SIEM de aula extremo a extremo](laboratorios/33-integrador.md)

## Anexos y materiales

- [A — 69 invocaciones Python ejecutadas](anexos/A-python-ejecutados.md)
- [B — 137 pruebas individuales](anexos/B-regresion.md)
- [C — 99 comandos/consultas de referencia](anexos/C-catalogo-referencia.md)
- [D — 72 recetas de diagnóstico](anexos/D-recetas.md)
- [E — 38 verificaciones de staging pendientes](anexos/E-staging.md)
- [F — 8 talleres integradores](anexos/F-talleres.md)
- [H — 52 invocaciones adicionales ejecutadas](anexos/H-cli-ejecutados.md)
- [J — Guía operativa Wazuh: VM, puertos, agentes, reglas, FIM](anexos/J-guia-wazuh.md)
- [K — Guía operativa Suricata: PCAP, configuración, firma y EVE](anexos/K-guia-suricata.md)
- [L — Guía OpenSearch: mappings, búsquedas, acceso y restore](anexos/L-guia-indexer.md)
- [M — Plan de adopción gradual para VPS y SaaS](anexos/M-plan-vps.md)
- [Configuraciones de referencia XML/YAML/JSON/regla Suricata](referencia/README.md)
- [18 plantillas CSV](plantillas/README.md), [evaluación y soluciones](evaluacion.md), [glosario](glosario.md), [registro de pruebas](registro-pruebas.md).
- [38 fuentes oficiales adicionales R797–R834](../../docs/referencias.md).

## Reproducibilidad

~~~bash
python3 -B -m unittest discover -s tests -p test_siem26.py -v
python3 -B codigo/integrador.py
python3 -B codigo/gate.py
~~~

**Resultado observado**: 137 pruebas aprobadas, 258 invocaciones registradas. Gate 33/71 PASA_LOCAL y 38 NO_EJECUTADO, PENDIENTE. Las reglas y configuraciones de producto se prepararon para VM de aula, no se validaron en los motores. El código utiliza SQLite real y crea PCAP inocuo offline, sin capturar ni transmitir; ninguna aplicación real, cuenta, agente, red ni infraestructura fue evaluada. No activar acciones disruptivas. Ver [alcance](../../docs/seguridad-laboratorios.md).

**Siguiente unidad:** [módulo 27 — Respuesta a incidentes, forense y restauración](../27-respuesta-forense-restauracion/README.md).
