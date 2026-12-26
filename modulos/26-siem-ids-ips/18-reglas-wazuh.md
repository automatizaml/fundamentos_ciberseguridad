# 18. Reglas: ID, level, fields, encadenamiento

[Índice del módulo](README.md) · [Código relacionado](codigo/reglas.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de reglas: id, level, fields, encadenamiento. **Prerrequisito:** M24-M25 y las secciones anteriores.

Regla empareja propiedades y traduce a señal. ID identifica; level es prioridad/severidad según producto, no probabilidad/impacto. Description explica observación, groups categoría. Wazuh 4.14 reglas locales IDs 100000–120000 recomendados; comprobar colisión. No editar paquetes actualizables.

100260 decoded_as json, field lab26.event exacto auth, lab26.result exacto denied. Positivo level5 esperado; allowed negativo. Umbral de almacenamiento/notificación puede excluir regla, logtest no prueba indexación. if_sid vincula regla anterior en evaluación; if_matched_sid coincidencias históricas en ventana. Frequency/timeframe/same_field requiere test del motor, no asumir equivalente al SQL.

Para correlación actor+tenant, no username global; clave opaca vinculada por backend. XML de aula de un tenant, mismo actor ficticio, sin respuesta activa. Rule 100262 espera alerta EVE con SID marcador. SID de red y ID Wazuh son namespaces distintos.

Ciclo: commit XML local, revisión sintaxis y IDs, logtest positivo/negativo, prueba de alertas indexadas, salud, rollback. No activar aislamiento por nivel alto. Detección y autorización son controles distintos. Prueba regla atomica y compara con salida de modelo.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a reglas.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R801 — [Wazuh 4.14 Rules Syntax](https://documentation.wazuh.com/4.14/user-manual/ruleset/ruleset-xml-syntax/rules.html). Campos, IDs, frecuencia y relaciones.
- R804 — [Wazuh 4.14 Testing decoders and rules](https://documentation.wazuh.com/4.14/user-manual/ruleset/testing.html). Logtest y sesiones.
