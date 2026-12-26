# Lección 45 — Ejercicio tabletop, pruebas de respuesta y mejora continua

[Índice](README.md) · [Anterior](44-arquitectura.md) · [Siguiente](46-integrador.md)

## Desarrollo técnico

Tabletop es ensayo de decisiones con narración y evidencia sintética, no atacar ni provocar fallas reales. Definir objetivos: reconocer alerta, asignar owner, verificar scope, preservar evidencia, distinguir confianza/impacto, proponer acción aprobada, continuidad y retest. Roles: facilitador entrega tarjetas, analista clasifica, dueño decide, observador registra métricas. Tarjetas de aula: (1) pérdida canario, (2) cambio de policy sin ticket, (3) evento inesperado permitido, (4) evidencia de ticket contradice hipótesis, (5) propuesta afecta DB crítica, (6) backup no comprobado; no datos reales. Sin ejecución de acciones, no notificaciones externas. Simular timestamps e hitos, no afirmar secuencia de incidente real.

Tiempos de respuesta: Td y Ta, completar owner y next step, evidencias, criterio de cierre. Facilitar información de forma incremental: missing no false, fuente contradictoria no ignorar. Cierre por resolución y revisión, no todos los problemas se resuelven en ejercicio. Retrospectiva: qué funcionó, qué faltó, qué evidencia cambiaría prioridad, mejoras de rule/owner, due date y retest. Diferencia test local de plataforma: fixture_replay prueba condición, casos/soar estado, no visibilidad EDR. Ejercicio puede aprobar proceso pero no certificar infraestructura. Usar anexos para controles de staging pendientes y aceptación.

## Práctica y evidencia

- [Laboratorio 25: fixture_replay](laboratorios/25-fixture_replay.md) · [Código](codigo/fixture_replay.py)
- [Laboratorio 02: casos](laboratorios/02-casos.md) · [Código](codigo/casos.py)
- [Laboratorio 05: sla](laboratorios/05-sla.md) · [Código](codigo/sla.py)
- [Laboratorio 26: medicion](laboratorios/26-medicion.md) · [Código](codigo/medicion.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R756, R758, R759 en el [catálogo de fuentes](../../docs/referencias.md).
