# 11. Copias verificadas y límites de adquisición física

[Índice](README.md) · [Código relacionado](codigo/adquisicion.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Adquisición física captura representación de medio a nivel bloques (bajo procedimiento especializado, control de escritura y formato adecuado); lógica selecciona archivos/registros. Diferente alcance y evidencia. Una copia de archivo no es imagen forense de disco, no incluye todos metadatos, slack, ACL, streams alternativos, sectores ni memoria. No usar dd con dispositivos reales; invertir origen/destino puede destruir datos. Material de aula: bytes sintéticos en source.bin, copia exclusiva evidence.bin dentro de directorio temporal propio. No interactúa con discos, mounts o dispositivos.

Implementación abre origen regular con O_NOFOLLOW, verifica tipo/tamaño y fstat antes/después, lee máximo bounded, escribe destino xb para no sobrescribir, fsync de archivo y compara bytes/hash. Presupuesto de directorio controlado, sin adversario concurrente; no garantiza snapshot atómico ni persistencia completa de directorio o resistencia TOCTOU. No es herramienta genérica de adquisición. Si archivo cambió (mtime/ctime/size), error. Si symlink, O_NOFOLLOW rechaza. Si destino ya existe, falla en vez de destruir evidencia. No recolectar ficheros ajenos ni historial personal.

En operación real: especialistas determinan live/dead, hardware/software write-blocker y formato; preservar cadena y permisos; documentar alteraciones inherentes y validar instrumento. Hash calculado sobre copia sólo prueba bytes leídos, no representatividad de disco vivo. Si se requiere capacidad probatoria, validar metodología y asesoría aplicable.

Ejercicio: crear temporal con contenido ficticio, observar hash, probar sobrescritura rechazada y límite menor; no adaptar a rutas arbitrarias ni usar permisos privilegiados.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con adquisicion.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R839 — [RFC 3227 (2002)](https://www.rfc-editor.org/info/rfc3227/). Colección y archivo de evidencia; histórico conceptual.
- R842 — [SWGDE forensic acquisitions](https://www.swgde.org/documents/published-complete-listing/17-f-002-best-practices-for-computer-forensic-acquisitions/). Diseño de adquisición; no ejecutada nativamente.
