# 05. JSONL, decodificación, backpressure y rechazos

[Índice del módulo](README.md) · [Código relacionado](codigo/ingesta.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de jsonl, decodificación, backpressure y rechazos. **Prerrequisito:** M24-M25 y las secciones anteriores.

Una línea JSONL representa objeto completo. Es útil para streaming y recuperación, pero escritura incompleta, rotación o límite de línea pueden truncarla. Aceptar JSON no garantiza contrato semántico. Separar sintaxis, tipos, autorización de origen, transformación e indexación.

Un parser robusto impone tamaño/profundidad y evita ambigüedad: parsers pueden aceptar claves repetidas y quedarse con última, o constantes NaN fuera de JSON. Si componentes interpretan la clave diferente, discrepancia de seguridad. Python rechaza claves duplicadas, no finitos, distintas raíces y línea grande. Errores contienen número de línea y clase, no contenido. Es práctica de datos pequeños, no parser streaming para carga hostil: limitar lectura antes de materializar.

Si falla un evento, no bloquear indefinidamente cola. Rechazo permanente (mapping) vs fallo temporal (saturación). Rechazo mantiene referencia/hash y motivo; retry, backoff limitado con jitter. Dead-letter también necesita ACL, retención y redacción. Nunca volcar errores completos a canal público.

Reconciliación: entradas = nuevas aceptadas + duplicadas + conflictos + rechazadas + pendientes. Define unidad: intentos o únicos. La integración incluye línea mal formada y conflicto. Ejercicio: insertar una línea con dos claves idénticas; comprobar que no se elige valor arbitrario.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a ingesta.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R802 — [Wazuh 4.14 localfile](https://documentation.wazuh.com/4.14/user-manual/reference/ossec-conf/localfile.html). Configuración de recolección.
- R803 — [Wazuh 4.14 JSON decoder](https://documentation.wazuh.com/4.14/user-manual/ruleset/decoders/json-decoder.html). Decodificación JSON.
- R824 — [OpenSearch Bulk API](https://docs.opensearch.org/latest/api-reference/document-apis/bulk/). Estados por elemento.
