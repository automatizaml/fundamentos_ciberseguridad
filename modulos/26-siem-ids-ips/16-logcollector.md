# 16. Recolectar JSONL, journald y logs sin secretos

[Índice del módulo](README.md) · [Código relacionado](codigo/ingesta.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de recolectar jsonl, journald y logs sin secretos. **Prerrequisito:** M24-M25 y las secciones anteriores.

Logcollector lee archivos/canales según plataforma. Wazuh 4.14 localfile log_format json + location lee JSON por línea. Fragmento XML no reemplaza ossec.conf. Ver archivo efectivo de agente, permisos, owner, rotación, formato, filtro. No apuntar a directorio global de secretos.

Firmatraza: auditoría estructurada separada de debug; event_id, UTC, request_id opaco, decisión, razón categórica. Nunca OTP, magic-link, RUT, correo, documento, Authorization ni cookie. Nginx URI puede incluir token en query; sanitizar productor, no sólo UI. Deepquery no prompts/chunks; usar ID opaco y decisión. Linux auth log vs journald depende de distro, validar fuente.

Rotación: inode diferente, truncación y offsets. Puede repetir/perder líneas; probar canarios antes/después de rotación. Reconciliar por ID. Pérdida de una fuente no se ve mirando última línea de otra.

Rutas VM /var/log/lab26/app.jsonl y eve.json en fragmento. Escritor de aula, emitir positivo/negativo y observar. Si no llega, revisar permisos, config efectiva, agente, manager y timestamp; no elevar permisos globalmente. No usar logs reales.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a ingesta.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R802 — [Wazuh 4.14 localfile](https://documentation.wazuh.com/4.14/user-manual/reference/ossec-conf/localfile.html). Configuración de recolección.
- R803 — [Wazuh 4.14 JSON decoder](https://documentation.wazuh.com/4.14/user-manual/ruleset/decoders/json-decoder.html). Decodificación JSON.
- R805 — [Wazuh 4.14 log collection](https://documentation.wazuh.com/4.14/user-manual/capabilities/log-data-collection/index.html). Recolección.
