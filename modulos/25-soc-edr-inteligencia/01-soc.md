# Lección 01 — SOC: operación defensiva, propósito, límites y resultados medibles

[Índice](README.md) · [Siguiente](02-modelos.md)

## Desarrollo técnico

Un SOC (Security Operations Center) es una capacidad organizacional de detectar, analizar, priorizar y coordinar respuestas, no un software. Un SIEM centraliza y analiza eventos (M26), un EDR observa y puede responder en endpoints, un XDR vincula señales de varios dominios, un SOAR coordina automatizaciones; ninguno equivale al equipo, los acuerdos y la responsabilidad. Un panel con alertas no garantiza que alguien pueda interpretar o actuar. En una pyme, la capacidad puede comenzar con un responsable asignado, ventanas de atención, un proveedor externo para incidentes y runbooks ensayados. No prometer atención 24x7 si no hay turnos y cobertura.

| Entrada | Transformación | Salida |
|---|---|---|
| Telemetría con contrato (M24) | Validación y alcance | Evento confiable según origen |
| Eventos y contexto | Regla/analítica | Alerta como hipótesis |
| Alertas y evidencias | Triage y correlación | Expediente con prioridad |
| Expediente | Revisión y autorización | Decisión defensiva |
| Resultado y retest | Aprendizaje | Mejora de control y detección |

La función Detect de CSF 2.0 se relaciona con otras funciones, no opera aislada; Govern organiza responsabilidades, Identify y Protect establecen contexto/controles, Respond y Recover coordinan respuesta y restauración. M25 enfatiza personas, capacidades y CTI; M26 motores de correlación, M27 incidente/forense/recuperación. En un SaaS, prueba acceso autorizado y denegado con datos ficticios. Distingue hallazgo, sospecha, incidente confirmado, evento benigno autorizado y falta de evidencia. Los 31 controles de gate local no certifican una operación real. Invierte en cobertura verificable y capacidad de respuesta antes de contar cantidad de herramientas.

## Práctica y evidencia

- [Laboratorio 32: gate](laboratorios/32-gate.md) · [Código](codigo/gate.py)
- [Laboratorio 06: cobertura](laboratorios/06-cobertura.md) · [Código](codigo/cobertura.py)
- [Laboratorio 02: casos](laboratorios/02-casos.md) · [Código](codigo/casos.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R756, R757, R759 en el [catálogo de fuentes](../../docs/referencias.md).
