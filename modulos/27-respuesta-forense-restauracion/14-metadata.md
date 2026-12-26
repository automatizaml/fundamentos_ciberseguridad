# 14. Metadatos y tiempos de archivo: qué puede y qué no probar

[Índice](README.md) · [Código relacionado](codigo/metadata.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

mtime suele indicar modificación de contenido según filesystem, ctime en Unix cambio de estado/inode, no creación; atime acceso según políticas (relatime/noatime), birthtime cuando soportado. Ninguna marca aislada es prueba exacta de acción humana; reloj, copiado/restauración, modificaciones administrativas o granularidad afectan interpretación. Windows y filesystem varían. No confundir timestamp de registro de log con mtime archivo que lo contiene. Un archivo restaurado puede conservar fecha anterior por herramienta. Registrar método y sistema fuente.

El laboratorio inspect usa lstat de archivo regular propio, tamaño, mtime_ns, ctime_ns, modo bits; rechaza directorio y symlink. El número de nanosegundos indica unidad de representación, no precisión física garantizada. No se leen metadatos de archivos reales. Crear temporal y observar tamaño; si se cambia modo o contenido, comparar, sin atribuir autor. Para hash y metadata, realizar adquisición controlada, conservar relaciones con ID y ruta lógica (no datos sensibles). No seguir symlinks inesperados.

Ejemplo FIM: cambio de bytes y mtime cercano a deploy. Ticket puede corroborar cambio autorizado, no basta mtime. Si no hay ticket, hipótesis alternativa: update legítimo, error de configuración, acceso no autorizado. Fuente de auditoría puede discriminar. La investigación conserva hechos y limita afirmaciones. Los especialistas pueden usar herramientas de imagen contra copia de evidencia conforme a procedimiento; esta práctica no recolecta metadatos ajenos.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con metadata.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R839 — [RFC 3227 (2002)](https://www.rfc-editor.org/info/rfc3227/). Colección y archivo de evidencia; histórico conceptual.
- R840 — [RFC 3339 (2002)](https://www.rfc-editor.org/info/rfc3339/). Representación temporal.
