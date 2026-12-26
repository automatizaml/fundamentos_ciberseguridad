# Lección 18 — Threat hunting: hipótesis, población, fuente y búsqueda reproducible

[Índice](README.md) · [Anterior](17-xdr.md) · [Siguiente](19-kql.md)

## Desarrollo técnico

Hunting defensivo busca evidencia de hipótesis relevantes no necesariamente alertadas. Comienza pregunta falsable: "¿existe cambio de autorización no aprobado en tenant de aula dentro de ventana?" Define universo, owner, fuente, tiempo UTC, alcance, campos mínimos, limitaciones. Hunting no es escaneo de activos ajenos ni prueba de explotación. Consulta de datos no es respuesta; salida vacía puede hipótesis no observada, fuente ausente, parser, error de scope o retención. Requiere permiso y costo. Documenta exacta query, parámetros, versión y resultado, sin exportar PII. Revisa negativo conocido y positivo de control.

hunting.py SQLite in memory carga cuatro filas, SELECT action,outcome,count WHERE tenant=? AND t BETWEEN ? AND ? GROUP BY. Parameter binding evita interpolación; autoriza el tenant en upstream (la función no verifica identidad). Ventana≤3600 y orden válido, inclusiva; no acceso de producción. Tenant-a produce denied y unapproved, tenant-b distinta población. Contrasta SQL con KQL (Defender XDR, tablas dependen licencia) y LogQL M24: lenguajes diferentes, no copiar indiscriminadamente. Hipótesis posterior: un permiso inesperado podría ser deploy válido, confirmar ticket/policy version y si hubo acceso real. Si falta metadata de ticket, UNKNOWN. El hunting puede originar nueva regla tras validar positivos/negativos y revisión; no automatizar acción por un resultado.

## Práctica y evidencia

- [Laboratorio 13: hunting](laboratorios/13-hunting.md) · [Código](codigo/hunting.py)
- [Laboratorio 24: tiempo](laboratorios/24-tiempo.md) · [Código](codigo/tiempo.py)
- [Laboratorio 15: hipotesis](laboratorios/15-hipotesis.md) · [Código](codigo/hipotesis.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R763, R760, R761, R759 en el [catálogo de fuentes](../../docs/referencias.md).
