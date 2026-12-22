# Lección 03 — Modelo de datos de log: timestamp, actor, acción, resultado y versión

[Índice](README.md) · [Anterior](02-arquitectura.md) · [Siguiente](04-tiempo.md)

## Desarrollo técnico

Un string libre ofrece contexto humano pero es ambiguo al correlacionar. Evento estructurado debe tener contrato (ID, versión de esquema, autoridad, reloj, sujeto, acción, objeto/clase, decisión, correlación). JSON es sintaxis: dos apps codifican success como true, ok o 200, incompatibles. Define catálogo de acciones/resultados y valida tipos/tamaños. IDs estables para replay y generación de fuente si reinicia.

~~~json
{"event_id":"evt-1","source":"api","action":"document.read","outcome":"denied","event_time":"2026-12-22T10:00:00Z","ingest_time":"2026-12-22T10:00:02Z","actor":"actor-a","tenant":"tenant-a","trace_id":"trace-a"}
~~~

evento.py usa contrato cerrado sin versión para aula; en real versiona, añade schema registry y reglas de compatibilidad. Acepta caracteres ASCII acotados y rechaza líneas nuevas, evita logs aparentes. No usar mensaje de excepción sin tratamiento, URL completa, consultas SQL, tokens, documentos o prompts. Validar al emitir e ingresar; fuente no elige arbitrariamente tenant o actor autorizado. Ingest_time no sustituye event_time. Diferencia dos segundos; desfase puede producir negativa. ID traza agrupa operación; no autoriza ni identifica evento. Prueba agregar campo inesperado; debe fallar. Contabilizar inválidos y decidir cuarentena minimizada, no escribir crudo a otro destino.

## Práctica y evidencia

- [Laboratorio 02: evento](laboratorios/02-evento.md) · [Código](codigo/evento.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R692, R696, R755 en el [catálogo de fuentes](../../docs/referencias.md).
