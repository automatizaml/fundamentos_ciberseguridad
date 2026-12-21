# Fixtures sintéticos

[Índice](../README.md)

La autoridad de identidad está en codigo/identidad.py y las filas/esquema en codigo/modelo.py; se crean de nuevo en cada ejecución. A y B son organizaciones ficticias. Las instantáneas CSV y JSON sirven para comparar el modelo con resultados, no configuran un servicio real. El snapshot PostgreSQL nativo es diferente y se define en cada SQL; no se ejecutó. No reemplazar por datos privados.

- [documentos.csv](documentos.csv): filas iniciales de SQLite.
- [controles.json](controles.json): estados observados de integrador.
- [actores.csv](actores.csv): identidades sintéticas, no credenciales.
