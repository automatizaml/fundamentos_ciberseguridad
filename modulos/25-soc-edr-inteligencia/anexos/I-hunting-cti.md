# Anexo I — Práctica razonada de hunting e inteligencia, de la pregunta al expediente

[Índice](../README.md). No hay red ni plataforma real. Reutilizar sólo datos fabricados de módulo.

## 1. Query reproducible

La pregunta es si tenant-a presenta cambio no aprobado o denegación en ventana de aula. El dataset incluye cuatro eventos en hunting.json. Consulta SQL parametrizada del programa hunting.py utiliza BETWEEN inclusivo. Para un pipeline incremental, prefiere t>=start AND t<end, con checkpoint. Seleccionar source/owner/tenant derivado del principal antes de query; usuario no elige tenant arbitrario. Si la población tiene 1.000 episodios pero sólo 500 llegan al collector, un conteo de 0 no prueba ausencia; revisar cobertura. Usa jq sobre fixture para comparar, no confundir query con autorización.

Ejemplo de cardinalidad join: tabla alertas A={a1,a2} y evidencia B={e1,e2,e3}, mismo activo: join por activo da seis combinaciones. Join por alert_id e identificación de fuente reduce ambigüedad; dedup previo y conserva evidence_ref. Si A y B sólo comparten host/PID sin boot/guid, no afirmar causalidad. Diferente tenant nunca se une sólo por IP o tiempo. Usa correlacion.py y procesos.py; las tuplas no son identificadores nativos. KQL de referencia debe validar existencia columnas, permisos y retención. Consulta de metadatos agregados, no comandos, mensajes de procesos ni destinos. Cuando no hay datos, anotar hipótesis no observada, permiso/rango/ausencia de sensor.

## 2. Intelligence pipeline

~~~text
PIR -> source authorized -> schema/marking -> dedup+version -> review/context
                           |                                  |
                       invalid/conflict                   applicable?
                           |                                  |
                     review (no export)              query fixture + triage
                                                            |
                                                     feedback / expiry
~~~
Fija una pregunta relevante y dueño. Fuente primaria no vuelve verdadero todo contenido; si fuente secundaria replica la misma primaria, cuenta como una procedencia. Registra hora de ingestión, created/modified, fecha observación, validity, revoked, marking y evidencia de campos. Diferencia fecha de ingestión TAXII de modified STIX. Paginación more/next opaca, cursor sólo commit; un retry duplica y un loop se detiene. Modelo taxii.py limita páginas, pero no bytes/objetos por página; la política JSON referencia exige max100 y offline. Receptor real valida límite bytes/objetos, tipos y autenticación, protección de tokens, no ejecuta patrón ni contenido, no envía datos de cliente. Si v2 revoca v1, v1 tardía no activa; conservar histórico y reason. Intelstore usa PK (id,version) y latest, no protocolo completo.

## 3. Tabla de decisiones por evidencia

| Evidencia | Pregunta | Salida defensiva |
|---|---|---|
| IOC vigente y match exacto | ¿Scope y source confiables? | Lead para revisión |
| IOC expirado | ¿Coincidencia histórica con versión válida entonces? | Retrospectivo, sin bloqueo |
| Hash no esperado | ¿Release aprobado, fuente confiable? | Diferencia en bytes |
| Fuente CTI contradictoria | ¿Independencia y fecha? | Conflicto, owner y revisión |
| Activo afectado por KEV, expuesto | ¿Advisory/versión/impacto? | Atención urgente de vulnerabilidad |
| CVSS muy alto, versión desconocida | ¿Inventario acredita afectación? | Verificación prioritaria |
| Evento expected_deny | ¿Control funcionó? | Evidencia positiva de prevención |
| Unexpected allow confirmado | ¿Alcance y dueño? | Escalar revisión crítica, preservar evidencia |
| Señal sin canario | ¿Fuente completa? | Caso de calidad, no concluir seguro |

## 4. Expediente reproducible

Incluye caso ficticio, scope, autorización, tiempo de consulta UTC, query+versión, universo, campos, source health, evidencias (hash/ref), contradicciones, unknown, regla, respuesta propuesta, owner/reviewer y criterio de cierre. En tickets compartidos no incluir valor sensible. La respuesta no se ejecuta: acciones.py, soar.py y decision.py son simuladores o ledger locales. Un control positivo de fixture no demuestra eficacia en EDR real. Define el paso siguiente de menor impacto y si debería consultar a otro responsable. Retest tras cambio y ajustar política si evidencia lo justifica. Comparar precisión/recall por episodio con unknown y muestra declarada. El objetivo es una decisión defendible, no confirmar una hipótesis preseleccionada.
