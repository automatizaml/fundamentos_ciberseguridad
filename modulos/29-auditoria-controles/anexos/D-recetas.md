# D. Recetas de evaluación por evidencia

Cada receta orienta diagnóstico de aula, nunca prueba un sistema ajeno.

| # | Señal | Evidencia a contrastar | Decisión |
|---:|---|---|---|
| 1 | Sin autorización | scope y owner | HOLD, solicitar documento |
| 2 | Reviewer es owner | conflicto de interés | revisión independiente, no autoaprobar |
| 3 | Autorización vencida | fecha UTC | EXPIRED, nueva revisión |
| 4 | Tenant diferente | binding y scope | detener, no ampliar implícitamente |
| 5 | Activo ausente | inventario y autorización | no evaluar fuera de alcance |
| 6 | Criterio ambiguo | expected y referencia | especificar antes de test |
| 7 | Criterio cambia tras falla | historial de versión | preservar original, registrar nueva evaluación |
| 8 | Activo excluido | acta de scope | mostrar exclusión, no NA |
| 9 | NA sin aprobación | justificación | UNKNOWN |
| 10 | ID criterio repetido | matriz | rechazar duplicado |
| 11 | Población incompleta | marco y fecha | no generalizar, ampliar inventario autorizado |
| 12 | Muestra dirigida | método y supuestos | no estimar tasa general |
| 13 | Estrato sin cuota | población y cuotas | GAP, revisar selección |
| 14 | Cero fallas en 30 | n y muestreo | no afirmar cero riesgo |
| 15 | Entrevista sin test | criterio y métodos | no probar operación por declaración |
| 16 | Config existe | runtime y negativos | no afirmar eficacia |
| 17 | Captura sin fuente | ref, version y timestamp | REVIEW |
| 18 | Evidencia de otra versión | version criterio | no reutilizar, retest |
| 19 | Fecha de evidencia futura | reloj UTC | reject/UNKNOWN |
| 20 | Evidencia antigua | edad acordada | STALE |
| 21 | Hash distinto | manifest esperado | preservar, no sobrescribir |
| 22 | Head truncado | anclaje independiente | revisión de custodia |
| 23 | Dato sensible en informe | allowlist y revisión | minimizar, expediente privado |
| 24 | Resultado esperado cambiado | programa previo | no aprobar retrospectivamente |
| 25 | Negativo esperado DENY y retorna OK | observación válida | FAIL y analizar impacto |
| 26 | 403 de recurso inexistente | positivo confirma recurso | no acredita autorización |
| 27 | Test no ejecutado | estado y razón | NOT_RUN, no PASS |
| 28 | Positivo pasa, negativo falta | requeridos | PARTIAL |
| 29 | Falla y positivos | evidencia válida | FAIL |
| 30 | Todos NA no aprobados | aplicabilidad | UNKNOWN; denominador |
| 31 | Cobertura y aprobación mezcladas | denominadores | reportar ambas |
| 32 | Denominador cero | n aplicable | None, no 100% |
| 33 | Score alto y crítico FAIL | gate críticos | HOLD |
| 34 | CVSS aplicado a todo | tipo de hallazgo | prioridad contextual, no CVSS inválido |
| 35 | Impacto desconocido | evidencia/confianza | P2_REVIEW de aula |
| 36 | Hallazgo sin ref | expediente | no concluir falla |
| 37 | Causa no comprobada | hipótesis | no afirmar causalidad |
| 38 | Recomendación vaga | owner y criterio | acción verificable |
| 39 | Plazo vencido | due UTC y estado | OVERDUE, escalar |
| 40 | Excepción vencida | fecha y compensatorio | EXPIRED |
| 41 | Compensatorio sin prueba | evidencia y owner | HOLD, no PASS |
| 42 | Retest de otro tenant | scope | WRONG_SCOPE |
| 43 | Retest versión anterior | version y ref | HOLD_EVIDENCE |
| 44 | Retest sólo positivo | negativos requeridos | OPEN |
| 45 | Cambio exitoso sin retest | regresión y owner | no cerrar |
| 46 | Config falta | observación | UNKNOWN, no FAIL inventado |
| 47 | Valor bool 1 | tipo y expected | review FAIL contrato |
| 48 | Permiso excesivo | matriz resultados | over, remediación |
| 49 | Permiso legítimo bloqueado | under y criterio | regresión funcional |
| 50 | Misma versión distinta imagen | digest y catálogo | investigar drift |
| 51 | Dependencia inesperada | inventario | review, no CVE automático |
| 52 | RLS flag activo | rol efectivo y test | no certificar permisos |
| 53 | SQLite app pasa | límite de motor | no declarar PG RLS |
| 54 | Snapshot correcto | punto y consulta exacta | no prueba independencia ni servicio |
| 55 | CHECKDB no ejecutado | motor/destino | NO_EJECUTADO |
| 56 | Backup source único | dominio y credenciales | revisión independencia |
| 57 | SIEM sin salud | fuente y heartbeat | UNKNOWN |
| 58 | CAS rowcount cero | estado, versión y tenant | releer, no forzar |
| 59 | Owner no revisa | gate | HOLD |
| 60 | Prueba nativa no disponible | version/herramienta | NO_EJECUTADO, no sustituir por modelo |
| 61 | Informe dice certificado | scope y autoridad | corregir afirmación |
