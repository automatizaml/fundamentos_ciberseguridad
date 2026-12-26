# 31. Restaurar archivos propios: TAR y verificación de miembros

[Índice](README.md) · [Código relacionado](codigo/restore_files.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Un backup de archivos debe preservar identidad, rutas y contenido dentro del alcance. TAR contiene miembros con nombres, tipos, tamaños, enlaces y metadata; un archivo no confiable puede dirigir escritura fuera de destino, sobrescribir o crear links. No extraer material arbitrario. Python 3.12 tiene filtros de extracción, pero no bloquean todas clases de riesgo; política y límites adicionales. En el curso construimos TAR sin compresión en memoria con nombres allowlist config.json/document.txt, tamaño acotado, modo fijo. No extrae al filesystem: itera miembros, valida nombre, regularidad, tamaño, duplicados, lee bytes, verifica exacto. No acepta enlaces. No genérico ni garantía de parser adversario; sólo fixture propio.

Manifest por archivo permite comparar contenido antes/después. Hash del contenedor detecta diferencias exactas, pero dos TAR con mismos archivos y metadata distinta pueden tener hash distinto. Copia a disco de restauración requeriría ruta controlada, creación exclusiva, permisos, owner y prueba de symlink/espacio. No escribir encima del original. Backups cifrados/comprimidos tienen distintas capas de integridad; validar manifiesto desde canal confiable, verificar posibilidad de descifrar bajo autoridad, no almacenar llaves en backup junto a datos según riesgo.

Docker volúmenes: no confiar en contener imagen, porque datos están en volúmenes/bind mounts; integrar backup nativo DB con artefactos de app y configuración. No lanzar docker run ni montar socket ni volúmenes reales en curso. Ejercicio TAR propio de dos archivos, prueba enlace rechazado; comparar manifest y ausencia/extra.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con restore_files.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R846 — [Python 3.12 tarfile](https://docs.python.org/3.12/library/tarfile.html). Perfil TAR y riesgos extracción.
- R845 — [Python 3.12 hashlib](https://docs.python.org/3.12/library/hashlib.html). Hashes SHA-256.
