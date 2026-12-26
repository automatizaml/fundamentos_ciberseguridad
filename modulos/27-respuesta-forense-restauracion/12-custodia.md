# 12. Cadena de custodia: trazabilidad y límites de hash chain

[Índice](README.md) · [Código relacionado](codigo/custodia.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Cadena de custodia documenta adquisición, transferencias, almacenamiento, acceso y disposición. Cada registro incluye artifact_id, actor identificado bajo control, acción, timestamp, destino/alcance si procede, hash y motivo. Original protegido, copia trabajo separada, inventario de asignación. Hash chain permite detectar cambios si se compara con ancla externa confiable: hash_i=SHA256(canonical(seq,prev,data)). Si se altera actor de registro histórico, rehash esperado difiere; si se trunca cadena, head ya no coincide. Si un adversario recalcula toda cadena y sustituye head, no se detecta sin ancla confiable. Hash chain no es firma digital ni cadena legal validada.

Programa rechaza registro con campo faltante, duplicate event_id, tiempo decreciente. En realidad varios recolectores pueden registrar retroactivamente o clocks divergentes; la política debe separar timestamp de actividad y registro. Nuestro perfil exige orden cronológico de registros de custodia, no orden causal de eventos forenses. Para añadir corrección, nueva fila con referencia al original, no borrar. Guardar ancla en expediente controlado fuera de operador que escribe y auditar acceso. Cifrado y roles requieren diseño independiente.

Ejemplo E1 colectado por a, revisado por b. head guardado aparte. Modificar a→x: validate false; truncar última fila: false. El resultado sólo demuestra integridad relativa a head. No se afirma admisibilidad legal. En caso real, consulte procedimientos internos y jurídico, documente transferencia y autenticación de actor.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con custodia.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R841 — [SWGDE digital evidence collection](https://www.swgde.org/documents/published-complete-listing/18-f-002-2-0/). Alcance, documentación y adquisición.
- R842 — [SWGDE forensic acquisitions](https://www.swgde.org/documents/published-complete-listing/17-f-002-best-practices-for-computer-forensic-acquisitions/). Diseño de adquisición; no ejecutada nativamente.
