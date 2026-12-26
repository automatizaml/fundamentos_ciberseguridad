# 13. Imagen binaria de aula, offsets y validación

[Índice](README.md) · [Código relacionado](codigo/imagen.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Un artefacto binario puede examinarse por offsets, endianness, header y tamaños. Un parser debe delimitar datos; leer fuera de longitud puede causar resultados falsos y vulnerabilidades. Practicar con formato LAB27IMG original en memoria: 8 bytes magic, contador unsigned big endian 16 bits, luego por registro longitud de 16 bits y payload. No es imagen de filesystem, E01, AFF4, ISO ni formato probatorio. No hay datos eliminados ni carving de discos. Cada registro tiene offset absoluto de payload y SHA-256, sin imprimir contenido.

Ejemplo dos registros b"abc" y b"de": header 10 bytes; longitud registro1 ocupa bytes 10–11; payload comienza offset12 tamaño3; registro2 longitud offset15–16, payload offset17 tamaño2. Parser verifica header, campo longitud, truncación, trailing bytes. Digest de imagen completa distinto de cada registro; ambos permiten comprobar extracción y conjunto. El formato fijo sirve para enseñar relación entre archivo, segmento y evidencia conservada. La metadata de origen se preserva separadamente.

Si evidencia viene en formato nativo, usar herramienta validada y versión compatible, verificar hash de fuente y copia, alcance y cadena. Nunca interpretar bytes arbitrarios como evidencia de compromiso sin significado y contexto. Si header inválido o archivo truncado, señalar falla, no fabricar bytes faltantes ni ignorar datos para producir resultado deseado. Ejercicio cambia un byte de payload en copia, compara digest por registro; truncar último byte produce error. No modificar original.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con imagen.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R842 — [SWGDE forensic acquisitions](https://www.swgde.org/documents/published-complete-listing/17-f-002-best-practices-for-computer-forensic-acquisitions/). Diseño de adquisición; no ejecutada nativamente.
- R845 — [Python 3.12 hashlib](https://docs.python.org/3.12/library/hashlib.html). Hashes SHA-256.
