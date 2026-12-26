# Lección 04 — Del evento al expediente: workflow, hipótesis y cierre

[Índice](README.md) · [Anterior](03-roles.md) · [Siguiente](05-priorizacion.md)

## Desarrollo técnico

Evento es una observación; alerta indica una condición; caso agrupa trabajo; incidente confirmado requiere criterio y evidencia, no una palabra del fabricante. Un estado NEW debe pasar a TRIAGE; de allí investigación o descarte revisado, luego contención propuesta, resolución, cierre o reapertura. Resolver técnicamente no es cerrar: verificar impacto, datos, causa, recuperación, evidencia y tareas pendientes. Descartar benigno autorizado también requiere razón. Caso desconocido no debe cerrarse como benigno sólo porque pasó el SLA.

~~~text
NEW -> TRIAGE -> INVESTIGATING -> CONTAINMENT_PROPOSED
          |            |                    |
          v            v                    v
       DISMISSED     RESOLVED <-------- (revisión)
          |            |
          +----> CLOSED
                  |
             INVESTIGATING (reabrir)
~~~
El grafo de casos.py es una política de aula más pequeña que un sistema de gestión real. transition verifica aristas y revisión; no implementa persistencia ni credenciales, para eso cola.py y acciones.py prueban piezas SQLite separadas. Define invariante: no cerrar sin evidencia y revisor. Crea historial append-only de cambios, id, versión, hora UTC, actor autenticado, justificación y estado anterior; control de concurrencia para no perder edición. Un ticket con título ambiguo no es expediente. Incluye hypothesis, severity, confidence, asset, scope, impacted tenants (en privado), fuente, tiempo, consulta, contradicciones, responsable y criterio de cierre. Conservar evidencia de consulta y límites, nunca copiar datos sensibles a repositorio.

## Práctica y evidencia

- [Laboratorio 02: casos](laboratorios/02-casos.md) · [Código](codigo/casos.py)
- [Laboratorio 04: cola](laboratorios/04-cola.md) · [Código](codigo/cola.py)
- [Laboratorio 29: acciones](laboratorios/29-acciones.md) · [Código](codigo/acciones.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R756, R759, R758 en el [catálogo de fuentes](../../docs/referencias.md).
