# 17.05 — Trazabilidad de requisitos, controles y evidencias

[Índice](README.md) · [Laboratorio E](laboratorios/E-trazabilidad.md)

**Objetivo:** transformar hipótesis de diseño en pruebas planificadas e identificar vacíos sin inflar cobertura.

Un control especificado debe poder observarse. No basta escribir «autorización segura». Definir sujeto y recurso del ámbito, acción permitida y denegada, estado esperado, respuesta y efecto. El módulo 16 separó el oráculo de la ejecución. Aquí pedimos que cada requisito de amenaza tenga un caso de verificación, y que su resultado se relacione con la arquitectura y revisión específica.

| Amenaza | Requisito | Caso de aula |
|---|---|---|
| T02 | R02: contexto del borde verificable | P02, salto simbólico válido y directo rechazado |
| T04 | R04: separación al acceder a DB | P04, pendiente de DB real |
| T06 | R06: tarea acotada a ámbito | P06, contexto local |
| T07 | R07: identidad de artefacto | P07, manifiesto de contenido |
| T10 | R10: procedencia verificable | P10, bloqueado sin autenticidad |

El mapa de aula tiene 10 requisitos únicos. medir devuelve requisitos, con_prueba, pasa y filas de detalle. Una prueba asignada no es necesariamente una prueba ejecutada. Si no hay mapa, SIN_PRUEBA; si hay mapa pero no observación, NO_EJECUTADO. BLOQUEADO es distinto de FALLA. La función admite compartir un caso entre varios requisitos; documentar por qué una sola observación es suficiente. Una lista de amenazas con requisitos repetidos no incrementa el denominador de requisitos únicos.

En el pipeline integrador hay P01/P03/P05 sin ejecutar para identidad, auditoría y presupuesto operativo; R04 y R10 están bloqueados porque el modelo no implementa DB ni autenticidad de procedencia. Se pasan cinco requisitos de diseño sobre diez. El resultado no es una tasa de seguridad y no se usa para aprobar los restantes.

## Relación con ASVS, Top 10, SSDF y SAMM

ASVS organiza requisitos verificables de seguridad de aplicaciones. Top 10 es un documento de concienciación, no una lista completa de pruebas. SSDF estructura prácticas de desarrollo seguro. SAMM orienta mejora medible de procesos; no certifica automáticamente un artefacto ni reemplaza la verificación. El curso usa R01–R10 locales, no asigna identificadores normativos sin una correspondencia revisada. Vincular cada requisito de negocio con una versión concreta de una referencia externa, explicar su aplicabilidad y comprobar implementación. Para una plataforma real, además de cobertura por requisito se revisa evidencia de configuración, runtime, roles, entradas y consecuencias, tal como se practicó en el módulo 16.

**Ejercicio:** quita P01 del mapa, ejecuta el medidor y compara con un caso bloqueado. Explica cuál es un vacío de planificación y cuál un vacío de ejecución. Referencias R255, R256, R275, R277.
