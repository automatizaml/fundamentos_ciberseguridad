# Lección 48 — Expediente de aceptación: observabilidad y detección verificables

[Índice](README.md) · [Anterior](47-runbook.md)

## Desarrollo técnico

Expediente SaaS ficticio: topología/dominios fallo, inventario fuentes/owners, esquema/custodia, roles/tenant/retención, reloj y calidad. Métricas unidades y cardinalidad, panel/SLI, reglas positivos/negativos, ruta aviso/runbook. SIEM casos; evidencia suficiente y respuesta autorizada. Capacidad hipotética con margen y plan continuidad monitor. Ejecuta programas, suite, gate. 31 controles locales mecanismos/modelos, 32 NO_EJECUTADO staging. Gate PENDIENTE. No confundir parser local con Wazuh decoder, muestra texto con scrape, agregación Python con PromQL, SQLite con LogQL, spans con SDK, cadena hash con WORM o queue con restore infra. Negativos ausencia, malformed, duplicado, atraso, cruce tenant. Versión/fecha/comandos y límites.

Por pendiente recurso aula, responsable, criteria, costo, reversión, resultado. Nada producción ni real. Gate no habilita producción. M25 SOC/EDR/XDR/inteligencia profundiza capacidades/personas; M24 fundamenta señales. Defensa en capas preventivo→telemetría→análisis→respuesta→retest. Hacer una revisión cruzada: alguien puede reconstruir evidencia a partir de registros sin tener acceso a datos privados. Evaluar si monitoreo oculta pérdidas. Pregunta final: ¿qué dato haría cambiar tu diagnóstico?

## Práctica y evidencia

- [Laboratorio 32: gate](laboratorios/32-gate.md) · [Código](codigo/gate.py)
- [Laboratorio 01: pipeline](laboratorios/01-pipeline.md) · [Código](codigo/pipeline.py)
- [Laboratorio 29: evaluacion](laboratorios/29-evaluacion.md) · [Código](codigo/evaluacion.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R692, R693, R719, R725, R752 en el [catálogo de fuentes](../../docs/referencias.md).
