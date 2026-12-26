# Anexo D — 70 recetas defensivas de diagnóstico

[Índice](../README.md). Cada receta une síntoma a modelo local, análisis y evidencia. No constituye acción sobre sistemas reales.

| N.º | Escenario | Laboratorio | Razonamiento | Evidencia |
|---:|---|---|---|---|
| 1 | Alerta sin dueño | [casos](../codigo/casos.py) | Asignar triage y owner, no cerrar automático | Ticket y escalamiento |
| 2 | Cierre sin evidencia | [casos](../codigo/casos.py) | Exigir evidencia y reviewer independiente | REVIEW_REQUIRED |
| 3 | Reapertura | [casos](../codigo/casos.py) | Conservar historial y revisar hipótesis | CLOSED→INVESTIGATING |
| 4 | Riesgo alto incierto | [prioridad](../codigo/prioridad.py) | Separa confianza, impacto y criticidad | Puntaje ordinal y revisión |
| 5 | Alerta activa crítica | [prioridad](../codigo/prioridad.py) | Escala atención sin ejecutar cambio | P1 fixture |
| 6 | Cola duplicada | [cola](../codigo/cola.py) | PK y estado; reconciliar conflicto | ID repetido rechazado |
| 7 | Dos analistas reclaman | [cola](../codigo/cola.py) | Claim transaccional y lease en diseño | Asignaciones distintas |
| 8 | Starvation | [backlog](../codigo/backlog.py) | Medir edad y aplicar escalamiento aprobado | Edad y prioridad |
| 9 | SLA ambiguo | [sla](../codigo/sla.py) | Definir hitos y denominador | MTTD/ack diferenciado |
| 10 | Percentil alto con muestra pequeña | [sla](../codigo/sla.py) | Mostrar N y p95, no promesa | Nearest-rank |
| 11 | SOC saturado | [backlog](../codigo/backlog.py) | Llegadas, capacidad y pendiente por turno | Forecast |
| 12 | Técnica sin fuente | [cobertura](../codigo/cobertura.py) | No mark verde por regla instalada | NO_TELEMETRY |
| 13 | Parser falta | [cobertura](../codigo/cobertura.py) | Validar mapeo fuente | NO_PARSER |
| 14 | Sin prueba negativa | [cobertura](../codigo/cobertura.py) | No considerar cubierta | UNTESTED |
| 15 | Regla huérfana | [cobertura](../codigo/cobertura.py) | Asignar owner/retest | UNOWNED |
| 16 | Agente offline | [sensor](../codigo/sensor.py) | Compara heartbeat y contexto, no reiniciar sin plan | OFFLINE |
| 17 | Agente verde sin canario | [sensor](../codigo/sensor.py) | Verificar entrega extremo a extremo | BLIND |
| 18 | Política inesperada | [sensor](../codigo/sensor.py) | Comparar versión y ticket | POLICY_DRIFT |
| 19 | PID repetido | [procesos](../codigo/procesos.py) | Identidad host+boot+guid | Grafo correcto |
| 20 | Parent ausente | [procesos](../codigo/procesos.py) | Registrar hueco, no inventar causalidad | complete false |
| 21 | Grafo ciclo | [procesos](../codigo/procesos.py) | Revisar calidad de fuente | Rechazo |
| 22 | Marca de tiempo inválida | [procesos](../codigo/procesos.py) | Contrastar reloj y secuencia | Rechazo |
| 23 | Provider distinto | [normalizar](../codigo/normalizar.py) | Revisar channel y provider | Negativo |
| 24 | Campo no previsto | [normalizar](../codigo/normalizar.py) | Validar schema y minimización | Rechazo |
| 25 | Hash conocido | [hashes](../codigo/hashes.py) | Verificar bytes y procedencia, no seguridad total | APPROVED_BYTES |
| 26 | Hash cambia | [hashes](../codigo/hashes.py) | Correlacionar release/ticket | REVIEW_BYTES |
| 27 | Agente desaparece inventario | [baseline](../codigo/baseline.py) | Reconciliar fuente/retirada | missing |
| 28 | Versión app cambia | [baseline](../codigo/baseline.py) | Comparar manifest y owner | changed |
| 29 | Hunting vacío | [hunting](../codigo/hunting.py) | No-data vs hipótesis no observada | Scope y query fixture |
| 30 | Ventana excesiva | [hunting](../codigo/hunting.py) | Acotar tiempo y rango | Rechazo |
| 31 | Misma IP en múltiples tenants | [correlacion](../codigo/correlacion.py) | Exigir tenant+sesión+actor | No correlación indebida |
| 32 | Evento tardío | [correlacion](../codigo/correlacion.py) | Verificar ventana y reloj | No link |
| 33 | Dos reglas misma fuente | [agrupacion](../codigo/agrupacion.py) | No multiplicar evidencia | Group/identidad |
| 34 | Alerta repetida | [agrupacion](../codigo/agrupacion.py) | Dedup exacto por source+id | Un episodio |
| 35 | ID conflicto | [agrupacion](../codigo/agrupacion.py) | Registrar conflicto y revisar | ValueError |
| 36 | Contradicción | [hipotesis](../codigo/hipotesis.py) | No confirmar; hipótesis alternativa | REVIEW_CONTRADICTION |
| 37 | Datos faltantes | [hipotesis](../codigo/hipotesis.py) | Clasificar UNKNOWN | INCOMPLETE |
| 38 | Evidencia modificada | [evidencia](../codigo/evidencia.py) | Comparar manifest independiente | False |
| 39 | Hash coincide pero fuente no autorizada | [evidencia](../codigo/evidencia.py) | Verificar custodia/autoridad | No prueba real |
| 40 | IOC dominio case | [indicadores](../codigo/indicadores.py) | Canonicalizar perfil ASCII | Match |
| 41 | IOC expirado | [indicadores](../codigo/indicadores.py) | No activo; revisar histórico | False |
| 42 | IP compartida | [indicadores](../codigo/indicadores.py) | Relevancia contextual y no bloqueo | Lead, no incidente |
| 43 | TLP:RED externo | [tlp](../codigo/tlp.py) | No redistribuir sin permiso | False |
| 44 | AMBER+STRICT cliente | [tlp](../codigo/tlp.py) | Sólo organización | False |
| 45 | AMBER sin necesidad | [tlp](../codigo/tlp.py) | Restringir destinatario | False |
| 46 | Feed secundario | [cti](../codigo/cti.py) | Lead, contrastar primaria | LEAD_ONLY |
| 47 | Intel contradictoria | [cti](../codigo/cti.py) | Conservar versiones, revisar | CONFLICT_REVIEW |
| 48 | Indicador sin contexto | [cti](../codigo/cti.py) | Verificar scope PIR | OUT_OF_SCOPE |
| 49 | STIX patrón fuera perfil | [stix](../codigo/stix.py) | Rechazo, no eval | ValueError |
| 50 | STIX valid_until inválido | [stix](../codigo/stix.py) | No activar | ValueError |
| 51 | Cursor TAXII repetido | [taxii](../codigo/taxii.py) | Abortar, no loop | Rechazo |
| 52 | Versión vieja llega después | [intelstore](../codigo/intelstore.py) | Latest version, no revivir | revoked |
| 53 | Mismo ID/version conflictivo | [intelstore](../codigo/intelstore.py) | No sobrescribir | ValueError |
| 54 | KEV sin afectación confirmada | [vuln](../codigo/vuln.py) | Verifica inventario/advisory | VERIFY_INVENTORY |
| 55 | CVSS vs EPSS | [vuln](../codigo/vuln.py) | Distinguir severidad y probabilidad | Prioridad explicada |
| 56 | Límite histórico duplicado | [tiempo](../codigo/tiempo.py) | Ventana half-open | No evento exacto end |
| 57 | Evento esperado denied | [fixture_replay](../codigo/fixture_replay.py) | Control correcto, no P1 | Sin match |
| 58 | Cruce tenant inesperado | [fixture_replay](../codigo/fixture_replay.py) | Revisión según alcance y evidencia | Match fixture |
| 59 | FP alto | [medicion](../codigo/medicion.py) | Etiquetas por episodio, revisar rule/source | Precision |
| 60 | Unknown truth | [medicion](../codigo/medicion.py) | No convertir TN | Unknown separado |
| 61 | Propuesta crítica sin continuidad | [decision](../codigo/decision.py) | Escalar dueño y dependencias | ESCALATE_CONTINUITY |
| 62 | Solicitud fuera scope | [decision](../codigo/decision.py) | Detener | STOP_SCOPE |
| 63 | Aprobador igual solicitante | [soar](../codigo/soar.py) | Separación duties | DENY_APPROVAL |
| 64 | Aprobación vencida | [soar](../codigo/soar.py) | Nueva revisión | EXPIRED |
| 65 | Reintento propuesta | [soar](../codigo/soar.py) | Idempotencia | DUPLICATE |
| 66 | Edición stale | [acciones](../codigo/acciones.py) | CAS por versión/estado | STALE |
| 67 | Salto de estado | [acciones](../codigo/acciones.py) | Policy transition | INVALID |
| 68 | Plan retira DB | [segmentacion](../codigo/segmentacion.py) | Evaluar blast radius y RPO/RTO | REVIEW_DEPENDENCIES |
| 69 | Export de documento | [privacidad](../codigo/privacidad.py) | Allowlist previa y scope | Excluido |
| 70 | Gate parcial | [gate](../codigo/gate.py) | No promover; responsables y evidencia | PENDIENTE |
