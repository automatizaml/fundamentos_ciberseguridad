# 09. Volatilidad, preservación y decisiones de adquisición

[Índice](README.md) · [Código relacionado](codigo/metadata.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Volatilidad es probabilidad de que un estado cambie o desaparezca durante investigación. Memoria y estado de ejecución pueden cambiar muy rápido; colas y logs rotan; almacenamiento persistente puede ser alterado; backups externos pueden tener retención. RFC 3227 histórico propone priorizar volatilidad, no una lista rígida ni licencia para extraer todo. En sistemas cifrados, cloud y contenedores, el contexto importa. Apagar equipo elimina estados volátiles; mantener encendido puede continuar daño. No aplicar regla universal: escalar decisión a personal cualificado y autorizado. No se realizan dumps reales ni extracción de secretos en este módulo.

Fuentes posibles en entorno propio: logs de seguridad exportados por canal autorizado, historial de despliegue, eventos de control cloud, registros de acceso, backups, metadatos y snapshots. En vez de correr herramienta sobre host vivo, preferir exportación/acquisición permitida hacia un sandbox de evidencia, con riesgos descritos. Recolectar mínimo suficiente. Una snapshot de disco online puede ser crash-consistent, no necesariamente consistency de aplicación y no incluye memoria. Una copia lógica de DB conserva filas dentro de alcance, no slack space ni metadatos del sistema. La adquisición de disco real requiere especialistas, dispositivos y procedimientos de preservación; aquí se modela imagen binaria propia y copia regular.

Priorizar fuentes por riesgo de desaparición/valor de hipótesis y permiso. Registrar no recolectado y por qué. Si fuente puede cambiar durante adquisición, medir antes/después y reconocer limitación; no declarar imagen bit a bit completa desde un archivo selectivo.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con metadata.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R839 — [RFC 3227 (2002)](https://www.rfc-editor.org/info/rfc3227/). Colección y archivo de evidencia; histórico conceptual.
- R841 — [SWGDE digital evidence collection](https://www.swgde.org/documents/published-complete-listing/18-f-002-2-0/). Alcance, documentación y adquisición.
- R842 — [SWGDE forensic acquisitions](https://www.swgde.org/documents/published-complete-listing/17-f-002-best-practices-for-computer-forensic-acquisitions/). Diseño de adquisición; no ejecutada nativamente.
