# Registro de pruebas del módulo 31

Corte editorial: 26-12-2026. Ejecución local en Linux x86_64, Python 3.12.16, SQLite 3.55.0. No fecha de host como vigencia jurídica.

- 34 prácticas Python con fixtures sintéticos, 151 casos individuales de CLI, 151 tests de fixture y 7 tests de borde = **158 tests aprobados**.
- Todos los 34 CLI y 34 regresiones filtradas se ejecutaron correctamente; `demo.py all` produjo 151 coincidencias. Regresión completa en modo detallado y silencioso comprobada.
- SQLite real en memoria: selección parametrizada, roles de modelo, backup/restore y reconciliación. SHA-256/HMAC con biblioteca estándar, sin secreto real, cálculos de hora con datetime/zoneinfo.
- Ningún envío, firma real, documento personal, infraestructura, conexión a ANCI/DT, sistema externo, motor PostgreSQL/SQL Server ni prueba de producto real.
- 38 verificaciones de staging pendientes. Los modelos no determinan aplicabilidad ni conformidad jurídica. Catálogo de referencia no ejecutado como conjunto; comandos Python verificables en anexo A.

Salida de la regresión:

```text
Ran 158 tests
OK
```

Ver [resultados y comandos](anexos/A-python-ejecutados.md), [regresión](anexos/B-regresion.md), [staging](anexos/E-staging.md).
