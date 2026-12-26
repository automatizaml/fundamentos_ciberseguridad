# 20. Probar reglas sin contaminar producción

[Índice del módulo](README.md) · [Código relacionado](codigo/release.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de probar reglas sin contaminar producción. **Prerrequisito:** M24-M25 y las secciones anteriores.

Tres niveles: estructura, semántica del motor, extremo a extremo. ElementTree valida XML bien formado, no elementos/IDs de Wazuh. Logtest 4.14 procesa ejemplos por sesión y conserva contadores; no prueba transporte, indexer, permisos ni respuesta.

Secuencia en manager aula: inventariar versión, snapshot, revisar colisiones, incorporar reglas según docs (no reemplazar archivo), comprobar XML y validador específico, logtest con JSONL aula. Sesión nueva para negativo, repetir tres positivos consecutivos del actor aula para 100261 esperado si criterios reales se cumplen. Si ID distinto, inspeccionar phase2, orden, padres, niveles y contadores. No declarar fallo de producto sin comprender.

Extremo a extremo: agente aislado lee archivo de aula, canario, manager, índice, dashboard, consulta usuario autorizado y negativo. Fecha, versión, digest de config, ID, salida redactada y lag. Desactivar notificaciones y active response en aula; ninguna respuesta disruptiva.

Release exige revisión nueva y positivo/negativo/aprobación/rollback; resultado candidato staging, nunca producción. No realizar reglas en vivo con datos privados.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a release.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R801 — [Wazuh 4.14 Rules Syntax](https://documentation.wazuh.com/4.14/user-manual/ruleset/ruleset-xml-syntax/rules.html). Campos, IDs, frecuencia y relaciones.
- R804 — [Wazuh 4.14 Testing decoders and rules](https://documentation.wazuh.com/4.14/user-manual/ruleset/testing.html). Logtest y sesiones.
