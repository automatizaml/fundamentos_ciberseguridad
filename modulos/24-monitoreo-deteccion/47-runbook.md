# Lección 47 — Runbooks de diagnóstico: síntomas, evidencia y retest

[Índice](README.md) · [Anterior](46-implementacion.md) · [Siguiente](48-integrador.md)

## Desarrollo técnico

Panel 200 normal, logs vacíos: no-data vs cero, heartbeat, offsets/rotación, parse, ingest limits, storage/query/permisos. Colector vivo y canario ausente=stale pipeline. No reiniciar todo. p95 crece DB media estable: buckets/rutas, concurrency, waits, proxy/trazas, carga; curvas simultáneas no causalidad. Caen métricas varias: up/targets/discovery/scrape duration/red/monitor externo. Target removido absent no up0. Denegaciones tras release: versión policy/scopes/region/tests, no ampliar permisos para callar alarma. Disco lleno: fuente crecimiento/retención/cola/archivos abiertos, preservar crítica, no borrar global.

Runbook condición/fuente/autorización/hipótesis/consultas limitadas/evidencia/decisión/owner/escalamiento/stop/rollback/retest. Guarda evidencia mínima redactada, no tokens/PII. Priorizar seguridad/impacto, producción por procedimiento. D recetas no acciones automáticas. Retrospectiva mejora instrumentación/tests sin culpar operador. El resultado esperado para una consulta puede ser UNKNOWN por falta fuente. Un dashboard no es expediente; capturar query, rango, versión y contexto limitado.

## Práctica y evidencia

- [Laboratorio 31: watchdog](laboratorios/31-watchdog.md) · [Código](codigo/watchdog.py)
- [Laboratorio 28: calidad](laboratorios/28-calidad.md) · [Código](codigo/calidad.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R693, R726, R730 en el [catálogo de fuentes](../../docs/referencias.md).
