# Lección 19 — KQL y consultas de investigación XDR: esquemas, joins y coste

[Índice](README.md) · [Anterior](18-hunting.md) · [Siguiente](20-agrupacion.md)

## Desarrollo técnico

En Defender XDR Advanced Hunting, KQL opera sobre tablas de telemetría disponibles (p.ej. DeviceProcessEvents y DeviceNetworkEvents; AlertInfo y AlertEvidence). Antes de query, verificar workspace, licencia, role scope, tabla y columnas en documentación versionada. Limitaciones de retención y recursos cambian; no extrapolar. Selección temporal temprana y proyección sólo campos mínimos. Un join por DeviceId puede asociar procesos y eventos no relacionados; usar clave temporal/process unique identifier soportada, source y contexto. Identificadores personales, comandos y URLs pueden ser sensibles; evitar project * y exportar raws.

Ejemplo NO ejecutado, en tabla de referencia ficticia AulaEvents (no tabla nativa XDR):
~~~kusto
AulaEvents
| where EventTime between (datetime(2026-12-25T10:00:00Z) .. datetime(2026-12-25T10:05:00Z))
| where TenantRef == "tenant-a"
| summarize Eventos=count() by Action, Outcome
| order by Eventos desc
~~~
where filtra, summarize agrega, project selecciona, join relaciona, bin discretiza tiempo. En KQL entre es inclusivo; ventana half-open si se reanuda sin doble conteo. Join many-to-many puede multiplicar n×m: dos alertas y tres evidencias por activo dan seis filas, no seis incidentes. Primero agrupar por identidad y revisar cardinalidad. Query real sólo con acceso autorizado, no conectar cuentas. Anexo H incluye consultas nativas limitadas de referencia para sandbox, y SQL/JSON ejecutados localmente. La simulación SQLite prueba contrato, no motor KQL ni tablas reales. No evaluar capacidad XDR por acceso a UI.

## Práctica y evidencia

- [Laboratorio 13: hunting](laboratorios/13-hunting.md) · [Código](codigo/hunting.py)
- [Laboratorio 14: agrupacion](laboratorios/14-agrupacion.md) · [Código](codigo/agrupacion.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R763, R764, R765, R766, R767 en el [catálogo de fuentes](../../docs/referencias.md).
