# Lección 08 — Capacidad defensiva: backlog, guardias, costes y límites de atención

[Índice](README.md) · [Anterior](07-metricas.md) · [Siguiente](09-cobertura.md)

## Desarrollo técnico

Con capacidad c por ventana y nuevas entradas a, backlog B(t+1)=max(0,B+a-c). En modelo discreto c incluye tiempo investigación y traspaso, no EPS del SIEM. backlog.py comienza 10, entradas9,12,7, capacidad8 cada ventana: 11,15,14. Si B11 y entradas3, capacidad8:6,1,0. Cuando llegada promedio supera capacidad, espera se acumula. Aproximación de Little bajo equilibrio: promedio en sistema L=λW, requiere estacionariedad y misma unidad/población; no aplicar a picos o colas en crecimiento. Si 8 casos activos promedio y 4/h completados, ≈2h tiempo en sistema bajo supuestos. Prioridad/colas separadas alteran promedio. Modela picos y reserva para incidentes complejos, descanso y aprendizaje.

Para servicios pequeños no intentar ingerir todo ni habilitar 300 reglas sin capacidad de análisis. Reduce duplicados por episodio, enriquece alertas, tuning supervisado, no ocultar incidentes. Costos directos almacenamiento, licencias/licensing por endpoint/volumen según contrato, agentes, comunicaciones; indirectos on-call, falsos positivos, indisponibilidad y mantenimiento. No cotizar aquí. Presupuesto y SLO de atención, cobertura horaria declarada, fallback cuando persona ocupada o ausente. Diseña continuidad de SOC: monitor independiente, backup de casos/config, contacto alternativo, otra autoridad de aprobación. Prueba tabletop, no provocar fallo real.

## Práctica y evidencia

- [Laboratorio 01: backlog](laboratorios/01-backlog.md) · [Código](codigo/backlog.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R759, R757, R756 en el [catálogo de fuentes](../../docs/referencias.md).
