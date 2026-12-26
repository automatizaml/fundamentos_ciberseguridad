# 08. Forense digital y respuesta: pregunta, alcance, método

[Índice](README.md) · [Código relacionado](codigo/huella.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Forense digital busca hechos reproducibles a partir de artefactos, dentro de alcance legítimo. NIST SP 800-86 explica colección, examen, análisis y reporte; documento de 2006, valioso como estructura y no receta técnica actual. Respuesta busca limitar daño; forense busca preservación/explicación. A veces compiten: un proceso vive sólo mientras equipo encendido, una contención cambia estado. Debe decidir autoridad con riesgo y documentar cambios. No investigar datos de empleados/clientes sin autorización; legal, privacidad y dueño del servicio definen alcance y necesidad.

Pregunta forense: ¿qué operación observada ocurrió, en qué ventana y sobre qué activo/tenant? Antes de recolectar: objetivo, fuentes, ventana, permiso, datos mínimos, infraestructura de destino, formato, herramienta y versión, espacio, integridad, custodio y cadena. No "copiar todo por si acaso". Estimar volatilidad, acceso y posibilidad de alterar fuente. Si origen pertenece proveedor cloud, considerar exportación legítima con metadata y términos/procedimiento autorizado. No extraer memoria real, credenciales, keyrings ni datos externos en este curso.

Cadena: identificar original, copia de evidencia y copia de trabajo; verificar hash y tamaño; registrar herramienta, hora UTC, contexto y permisos; sellar manifiesto y preservar por política. Analizar sólo copia autorizada. Un digest coincide porque bytes coinciden bajo algoritmo, no prueba origen, autor, ni completitud. Los programas usan bytes/archivos propios. Instrumentar errores y registrar ausencia de fuente como limitación del análisis.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con huella.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R841 — [SWGDE digital evidence collection](https://www.swgde.org/documents/published-complete-listing/18-f-002-2-0/). Alcance, documentación y adquisición.
- R842 — [SWGDE forensic acquisitions](https://www.swgde.org/documents/published-complete-listing/17-f-002-best-practices-for-computer-forensic-acquisitions/). Diseño de adquisición; no ejecutada nativamente.
