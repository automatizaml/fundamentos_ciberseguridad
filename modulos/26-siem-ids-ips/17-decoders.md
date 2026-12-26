# 17. Decoders, predecodificación, JSON y campos dinámicos

[Índice del módulo](README.md) · [Código relacionado](codigo/decodificador.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de decoders, predecodificación, json y campos dinámicos. **Prerrequisito:** M24-M25 y las secciones anteriores.

Regla opera sobre campos disponibles. Decoder convierte bruto en estructura, no decide impacto. Wazuh logtest 4.14 muestra pre-decoding, decoding y filtering. Syslog predecode extrae metadata como host/program_name; JSON decoder campos dinámicos. Si decoder no coincide, no sirve cambiar level.

Ejemplo LAB26 event=auth result=denied actor=aula. Parser Python regex anclada a registro completo, enumeraciones cerradas, actor 1–32 caracteres. Devuelve tres claves o None, no emula OSRegex/PCRE2. JSON preferido {"lab26":{"event":"auth","result":"denied","actor":"aula"}}; regla referencia espera lab26.event y lab26.result. Confirmar phase 2.

Errores: regex sin ancla coincide "not denied", tipo variable, escaping, JSON anidado tratado como texto. Regex compleja consume CPU; no aceptar regex de usuarios. Casos positivo, negativo e inválido (espacio, registro largo, caracteres). No imprimir líneas privadas.

Para motor real, fichero propio y versión, comprobar XML, logtest en manager aula. Un parser Python válido no prueba Wazuh; capturar campos y rule IDs observados.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a decodificador.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R801 — [Wazuh 4.14 Rules Syntax](https://documentation.wazuh.com/4.14/user-manual/ruleset/ruleset-xml-syntax/rules.html). Campos, IDs, frecuencia y relaciones.
- R803 — [Wazuh 4.14 JSON decoder](https://documentation.wazuh.com/4.14/user-manual/ruleset/decoders/json-decoder.html). Decodificación JSON.
- R804 — [Wazuh 4.14 Testing decoders and rules](https://documentation.wazuh.com/4.14/user-manual/ruleset/testing.html). Logtest y sesiones.
