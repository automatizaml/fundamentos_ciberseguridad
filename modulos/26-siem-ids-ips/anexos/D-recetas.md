# Anexo D — 72 recetas de diagnóstico razonado

[Índice](../README.md). Sólo fixtures o VM propia autorizada; estados de plataforma no ejecutados. Cada receta inicia por una pregunta, no por un cambio. Medir, comparar, registrar stop; intervenir sólo en cambio de aula explícito.

| N.º | Síntoma | Evidencia / procedimiento | Interpretación y stop |
|---:|---|---|---|
| 1 | Dashboard abre pero no hay evento | [24-dashboard](../24-dashboard.md); Consulta rango exacto y último received, compara canario | Si canario viejo, investigar pipeline; si presente, vista/permiso |
| 2 | Manager active sin alerta | [20-logtest](../20-logtest.md); Phase 2 y 3 con JSONL propio | No restart; revisar decoder/rule/level |
| 3 | Canario agente no llega | [16-logcollector](../16-logcollector.md); Revisar archivo aula, permisos, config efectiva, heartbeat | Separar origen, agente y transporte |
| 4 | Heartbeat reciente pero auditoría ausente | [15-enrollment](../15-enrollment.md); Comparar último canario de cada fuente e inventario | Heartbeat no prueba localfile |
| 5 | Agente desconectado | [15-enrollment](../15-enrollment.md); Reconciliar último contacto, versión y ACL aprobada | No abrir puerto global |
| 6 | Nuevo agente no inscribe | [14-wazuh](../14-wazuh.md); Confirmar ruta enrollment rama y cert | No reutilizar clave |
| 7 | Identidades duplicadas tras clonar | [15-enrollment](../15-enrollment.md); Comparar inventario, agent ID y origen temporal | Retiro/reinscripción autorizada de aula |
| 8 | Versión incompatible | [14-wazuh](../14-wazuh.md); Registrar release de cada componente | Consultar soporte y migración, no combinar guías |
| 9 | API indexer visible públicamente | [37-rbac](../37-rbac.md); Matriz listeners y ACL del sandbox | Stop, revisión de arquitectura; no hacer producción |
| 10 | TLS rechaza conexión | [14-wazuh](../14-wazuh.md); CA/nombre/reloj/validez y configuración endpoint | No desactivar verificación |
| 11 | Certificado próximo a vencer | [14-wazuh](../14-wazuh.md); Inventario de CA, owner, vigencia y plan renovación | Cambio controlado, prueba y rollback |
| 12 | Log inválido | [05-ingesta](../05-ingesta.md); Parser parse línea ficticia, causa y posición | Rechazo separado, no volcar contenido |
| 13 | Campo duplicado JSON | [05-ingesta](../05-ingesta.md); Caso negativo test_duplicate_key | Rechazar ambigüedad antes de reglas |
| 14 | Fecha con zona incorrecta | [06-tiempo](../06-tiempo.md); utc y comparación con received | Reloj/revisión, no manipular reloj host |
| 15 | Eventos tardíos | [06-tiempo](../06-tiempo.md); Comparar lag y ventana/cutoff | Reprocesar con revisión, no reescribir alerta |
| 16 | Pico al volver de outage | [08-colas](../08-colas.md); Comparar event_time e ingest_time/backlog | Distinguir replay y pico de hechos |
| 17 | Backlog creciente | [08-colas](../08-colas.md); λ/μ, buffer, pérdida y espera | Escalar capacidad o reducir entrada autorizada |
| 18 | Drop de cola | [08-colas](../08-colas.md); Conservación entradas/aceptadas/perdidas | Hueco de cobertura explícito |
| 19 | Duplicado de evento | [07-deduplicacion](../07-deduplicacion.md); ID y hash, conteo INSERTED/DUPLICATE | No crear segundo hecho |
| 20 | ID igual payload distinto | [07-deduplicacion](../07-deduplicacion.md); Tabla conflicts, hashes y origen | Investigar, no overwrite |
| 21 | Conflicto tenant | [04-contrato](../04-contrato.md); Comparar binding de canal y afirmación del JSON | Rechazar, no reasignar |
| 22 | Bulk HTTP200 con errors | [12-bulk](../12-bulk.md); Clasificar items individualmente | Reintentar sólo recoverable |
| 23 | Bulk 429 | [12-bulk](../12-bulk.md); Lag, capacidad, estado por item, backoff | No reenviar indefinidamente |
| 24 | Bulk 400 mapping | [10-indices](../10-indices.md); Campo, tipo y versión de template | Dead-letter mínima, corregir contrato |
| 25 | Bulk 409 | [07-deduplicacion](../07-deduplicacion.md); Consultar ID/hash autorizado | Distinguir replay y colisión |
| 26 | flow_id redondeado | [31-eve](../31-eve.md); Comparar Python exacto con string mapping | No usar float |
| 27 | Campo dinámico inesperado | [10-indices](../10-indices.md); Rechazo strict, reconocer fuente | No abrir dynamic indiscriminadamente |
| 28 | Índice amarillo | [10-indices](../10-indices.md); Shards y réplicas no asignadas en aula | No borrar réplica productiva por estética |
| 29 | Índice rojo | [10-indices](../10-indices.md); Primarios ausentes, evidencia de salud | Stop, recuperación autorizada |
| 30 | Disco creciendo | [09-dimensionamiento](../09-dimensionamiento.md); EPS, bytes, factor índice, shards, reserva | Recalcular retención, no borrar sin hold |
| 31 | Muchos shards pequeños | [10-indices](../10-indices.md); CAT índices/shards sandbox y tamaño | Revisar rollover y patrón |
| 32 | Búsqueda no muestra recién escrito | [11-query](../11-query.md); Tiempo refresh y range, confirma count | No forzar refresh global |
| 33 | Terms top N no todos | [11-query](../11-query.md); Revisar sum_other_doc_count y límites | No interpretar gráficos como censo |
| 34 | Query tenant b visible para a | [37-rbac](../37-rbac.md); Negativo DLS/API con usuario a | Fallo crítico, stop y revisar roles |
| 35 | Filtro UI sin control API | [37-rbac](../37-rbac.md); Probar consulta/export sin filtro en aula | Filtro no seguridad |
| 36 | Token en log | [38-privacidad](../38-privacidad.md); Fixture con campo prohibido y allowlist | Corregir productor, proceso de incidente si real |
| 37 | FIM alto volumen | [21-fim](../21-fim.md); Matriz paths y cambios autorizados | Limitar alcance en staging, no apagar control a ciegas |
| 38 | FIM cambio inesperado | [21-fim](../21-fim.md); Hash, ticket y fecha; correlación audit | No revertir sin decisión |
| 39 | SCA desconocido | [22-inventario](../22-inventario.md); Última evaluación y políticas | No contar pass |
| 40 | Vulnerabilidad tras update | [22-inventario](../22-inventario.md); Inventario/versión/backport y fecha | No inferir explotación ni false positive automático |
| 41 | Regla 100260 no coincide | [18-reglas-wazuh](../18-reglas-wazuh.md); Logtest phase2 field names y phase3 | No subir level para resolver parse |
| 42 | Regla frequency no coincide | [19-frecuencia](../19-frecuencia.md); Sesión, same_field, ventana, grupos | Probar secuencia exacta |
| 43 | Negativo genera alerta | [20-logtest](../20-logtest.md); Ver rule id y descripción, versión y campos | Otras reglas pueden coincidir; ajustar hipótesis |
| 44 | Logtest positivo, índice ausente | [23-transporte](../23-transporte.md); Alerta local, transporte, threshold y mapping | No repetir cambios regla |
| 45 | SID coincide pero action allowed | [31-eve](../31-eve.md); Interpretar campo según modo | No prueba autorización app ni bloqueo |
| 46 | PCAP truncado | [28-pcap](../28-pcap.md); Parser roundtrip y longitudes | Regenerar sólo fixture propio |
| 47 | Checksum IPv4 malo | [28-pcap](../28-pcap.md); Prueba checksum en copia bytes | No cambiar validación motor para ocultar fallo |
| 48 | Motor -T falla | [29-reglas-suricata](../29-reglas-suricata.md); Config completa, SID/rev, keyword/versión | Stop, revisar versión |
| 49 | Replay no genera SID | [29-reglas-suricata](../29-reglas-suricata.md); Config -S, header/puertos/payload/checksum, EVE | No transmitir paquetes |
| 50 | Replay positivo sin negativo observado | [27-suricata-pipeline](../27-suricata-pipeline.md); Acta de dos paquetes, stats/control | No declarar recall o negativo validado |
| 51 | EVE flow sin alerta | [31-eve](../31-eve.md); event_type y SID; flow contexto | No tratar flow como amenaza |
| 52 | EVE stats sin IP | [31-eve](../31-eve.md); Separar perfiles event_type | No rechazar stats por exigir tupla |
| 53 | flow_id igual varios sensores | [32-flujos](../32-flujos.md); Namespace sensor/epoch | No join global por ID |
| 54 | NAT cambia tupla | [32-flujos](../32-flujos.md); Binding temporal autorizado | IP no identidad |
| 55 | TLS oculta URI | [26-topologia-red](../26-topologia-red.md); Mapa terminación TLS + app audit | No descifrar clientes |
| 56 | Docker interfaz errónea | [26-topologia-red](../26-topologia-red.md); Inventario red autorizada y health | No captura promiscua |
| 57 | Packet-loss alto | [33-perdidas](../33-perdidas.md); Delta y semántica backend, CPU por hilo | No optimizar sin medir |
| 58 | Counter reset | [33-perdidas](../33-perdidas.md); Identidad época y cur<prev | Marcar unknown |
| 59 | Flow memcap | [33-perdidas](../33-perdidas.md); Memoria, flujo y stats versionados | No aumentar límites automáticamente |
| 60 | EVE IO saturado | [33-perdidas](../33-perdidas.md); Tamaño evento y tasa/salida | Reducir tipos no requeridos con aprobación |
| 61 | Umbral reduce alertas | [30-threshold](../30-threshold.md); Matches vs emitidos, casos positivos | No inferir menos amenazas ni menos drop |
| 62 | Cambio ruleset | [34-rulesets](../34-rulesets.md); Hash/diff/positivo/negativo/rollback | Candidato staging, no despliegue |
| 63 | Falsa asociación host/red | [36-correlacion](../36-correlacion.md); Binding, ventana y tenant | No causalidad, retest hipótesis |
| 64 | Agrupación mezcla clientes | [36-correlacion](../36-correlacion.md); Clave tenant+asset+rule+window | Fallo crítico, separar |
| 65 | Snapshot dice OK | [13-retencion](../13-retencion.md); Restore separado, count y consulta ACL | Sin restore, riesgo abierto |
| 66 | Retención vencida pero hold | [13-retencion](../13-retencion.md); Modelo HOLD antes de edad | No borrar |
| 67 | No hay dato de etiqueta | [39-metricas](../39-metricas.md); Unknown explícito y tamaño muestra | No convertir TN |
| 68 | Caída de alertas tras release | [34-rulesets](../34-rulesets.md); Canario, fuentes y reglas anteriores | Stop si ceguera, rollback aprobado |
| 69 | Caso firma móvil sin cierre | [40-firmatraza](../40-firmatraza.md); Comparar expiración/UX/transporte, no RUT | No afirmar fraude |
| 70 | RAG deny con política nueva | [41-deepquery](../41-deepquery.md); Versión policy, decisión y scope autorizado | No extraer prompt |
| 71 | Backup Odoo sin restore | [42-odoo](../42-odoo.md); Acta restore de copia aula y RTO | Priorizar continuidad |
| 72 | IPS falla (tabletop) | [25-ids-ips](../25-ids-ips.md); Fail-open/closed, dependencia/RTO y responsable | No inline ni cambios reales |
