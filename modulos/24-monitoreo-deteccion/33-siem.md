# Lección 33 — SIEM: normalización, correlación, indexación, alertas y casos

[Índice](README.md) · [Anterior](32-trazas.md) · [Siguiente](34-wazuh.md)

## Desarrollo técnico

SIEM fuentes heterogéneas, esquema común, inventario autorizado, reglas y casos. Costo EPS, bytes, índice/retención. No SOAR (orquestación), EDR (telemetría/acciones endpoint), XDR (correlación multifuente), IDS (red) ni SOC (personas/procesos). M25 ampliará. Pipeline contrato→minimización→dedup→cola→normalizar/enriquecer→ventana→regla→alerta→triage→caso→respuesta→retrospectiva. pipeline.py local: validación, pseudónimos, dedup, SQLite y regla exacta; rechaza campo extra y conflicto ID con distinto outcome. No backend SIEM ni entrega distribuida. Evento individual vs regla agregada.

Caso: id, hipótesis, confianza, impacto/severidad, alcance, evidencias con hash/time, dueño, decisión/cierre. Separar operador, revisor, custodia. Match no ataque; validar contexto/cambios. No bloqueo IP/revocación automática por regla: disponibilidad y aprobación. Control cobertura fuente, edad, parsers, drops y canarios. Centralizar no garantía totalidad. Seleccionar eventos por propósito; retención crítica independiente, costo búsqueda. Integración con inventario y roles, no concatenar bases con datos privados sin evaluación.

## Práctica y evidencia

- [Laboratorio 01: pipeline](laboratorios/01-pipeline.md) · [Código](codigo/pipeline.py)
- [Laboratorio 26: ventana](laboratorios/26-ventana.md) · [Código](codigo/ventana.py)
- [Laboratorio 29: evaluacion](laboratorios/29-evaluacion.md) · [Código](codigo/evaluacion.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R692, R693, R747, R752 en el [catálogo de fuentes](../../docs/referencias.md).
