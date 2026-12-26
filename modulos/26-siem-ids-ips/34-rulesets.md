# 34. Rulesets: actualización y gobierno de cambios

[Índice del módulo](README.md) · [Código relacionado](codigo/release.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de rulesets: actualización y gobierno de cambios. **Prerrequisito:** M24-M25 y las secciones anteriores.

Ruleset es software: depende parser, keywords, protocolos, versión y topología. Update mejora cobertura o aumenta FP/CPU. Inventariar SID/rev, productor, hash, licencia, fecha, versión motor, categorías, overrides, pruebas y owner. No copiar conjuntos de terceros; una regla propia.

Suricata-update gestiona fuentes (puede descargar); no ejecutar offline. Staging con egress aprobado y procedencia, preparar copia, diff, -T config y -S reglas propias para taller, PCAP positivo/negativo, medir salidas. Test sintaxis no rendimiento. Wazuh reglas siguen revisión, logtest, pipeline.

N→N+1 candidato, comparación, aprobación, piloto, salud, expansión/reversión. Colisión o canario ausente: detener. Rollback regla no borra alertas generadas, persistir versión con señal. 5.x revisar esquema antes migrar XML 4.x.

Release exige revisión nueva, positivo/negativo, aprobación y rollback. Booleano de aprobación es modelo no autorización real. Candidato sólo staging. Réplica de fixture permite comparar señales y costos antes/después.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a release.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R810 — [Suricata 8.0.7 rules format](https://docs.suricata.io/en/suricata-8.0.7/rules/intro.html). Sintaxis firma.
- R811 — [Suricata 8.0.7 CLI](https://docs.suricata.io/en/suricata-8.0.7/command-line-options.html). Configuración, offline y -S.
- R817 — [Suricata 8.0.7 performance analysis](https://docs.suricata.io/en/suricata-8.0.7/performance/analysis.html). Salud, CPU y counters.
