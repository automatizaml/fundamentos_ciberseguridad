# 16.15 — Evidencia estructurada, hashes y reproducibilidad

[Índice](README.md) · [Laboratorio N](laboratorios/N-evidencia.md)

**Objetivo:** registrar un expediente reproducible y detectar una modificación del material de aula.

La evidencia tiene una cadena lógica: requisito → caso → entorno y revisión → entrada identificada → observación → oráculo → dictamen. Una captura de pantalla desconectada de la revisión pierde valor si el sistema cambia. Un hash ayuda a detectar que un objeto ya no es idéntico a otro previamente fijado, pero no prueba quién lo produjo, cuándo ni si describe la realidad.

El manifiesto de evidencia.py acepta solo cinco campos de nivel superior: caso, revisión, contrato, observación y resultado. Rechaza identificadores duplicados y campos extra. Para cada fila calcula SHA-256 de JSON codificado UTF-8, ordenando claves y eliminando espacios no necesarios. Se usa ensure_ascii=False y allow_nan=False para definir la representación de aula. El orden de claves de un objeto se normaliza; el orden de elementos de una lista se conserva. No se implementa RFC 8785 ni una canonicalización interoperable para cualquier JSON; el conjunto de valores sintéticos probados es pequeño.

```text
objeto de observación
    -> representación definida (JSON UTF-8)
    -> SHA-256
    -> manifiesto ordenado por caso
```

Si una observación cambia de PASA a FALLA, su digest cambia. Si se elimina una fila, el manifiesto completo ya no coincide. Si alguien tiene capacidad de sustituir filas y manifiesto simultáneamente, esta comparación no detecta manipulación frente a un ancla no protegida. Una firma con clave de control, almacenamiento de escritura restringida, sellado temporal y procedimientos de custodia pueden fortalecer la evidencia; esos mecanismos no están implementados aquí. Se discuten en módulos 10–12.

## Qué conservar

- versión verificable de fuente y dependencias, versión del intérprete y motor;
- identidad del fixture sintético y contrato, límites y caso;
- salida y comparación con el oráculo, resultados negativos y bloqueos;
- responsable/fecha de corte en el expediente, aunque el hash de la fila de aula no los incluya;
- artefacto realmente liberado, no una rama que podría cambiar.

No registrar secretos o datos personales reales en el repositorio. Un hash de un dato de baja entropía, como un id conocido, no lo anonimiza necesariamente; puede ser comprobado por terceros. El modelo no utiliza datos reservados. Una representación estable no prueba corrección de la observación: un resultado falso también tiene un hash.

**Práctica:** calcula el digest del ejemplo, cambia el orden de claves y después el resultado. Predice los dos efectos, verifica y conserva la observación original. Explica por qué un manifiesto local no equivale a cadena de custodia certificada.

Referencias: R267, R255; módulos 10 y 12.
