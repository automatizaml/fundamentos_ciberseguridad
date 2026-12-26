# Lección 20 — Deduplicación y agrupación de alertas, no de incidentes

[Índice](README.md) · [Anterior](19-kql.md) · [Siguiente](21-investigacion.md)

## Desarrollo técnico

Un incidente puede producir múltiples alertas correlacionadas; una alerta puede contener múltiples eventos, y algunos eventos aparecen en reglas correlacionadas. No contar alertas como incidentes ni borrar evidencia por agrupación. Clave defensiva debe incluir tenant, activo, hipótesis, periodo y versión, según objetivo. Replay exacto de misma fuente/ID no nuevo episodio; mismo ID distinto payload conflicto, no preferir latest sin prueba. No agrupar por nombre de regla global: riesgo cruzar clientes, activos y cambios de dueño.

agrupacion.py mantiene identidad source,id, compara payload dict y reúne por tenant,asset,hypothesis. a1 duplicado exacto se ignora; otro ID en mismo scope agrupa; distinto tenant separado. No implementa TTL ni ventana, estado memoria; real usar ventanas y retención, persistencia y tratamiento conflict. Merge split de casos reversible con historial, preserve eventos y razón. Si 10 hosts afectados por mismo change, incidente padre puede agrupar, pero evidencia y propietarios por host; si dos tenants comparten infraestructura no mezclarlos en interfaz sin autoridad. Si alertas derivan fuente común, corroboración no aumenta automáticamente. KPI de alerta agrupada vs raw permite medir reducción sin eliminar evidencia. Mantener trazabilidad y correlación independiente.

## Práctica y evidencia

- [Laboratorio 14: agrupacion](laboratorios/14-agrupacion.md) · [Código](codigo/agrupacion.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R766, R767, R759 en el [catálogo de fuentes](../../docs/referencias.md).
