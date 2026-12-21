# Registro reproducible de pruebas

[Índice](README.md). Fecha de ejecución: 21-12-2026. Debian 13.7, Linux 6.18.64 x86_64, Python 3.12.16, cryptography 50.0.0, SQLite 3.55.0, OpenSSL 3.5.10. Sin root, sin conectar servicios externos.

| Categoría | Resultado |
|---|---|
| Scripts Python | 32/32 salidas con código 0 |
| Clases de pruebas | 32/32 ejecuciones con código 0 |
| Suite consolidada | 153 pruebas OK |
| Pruebas individuales | 153/153 ejecuciones con código 0 |
| Matrices internas | IAM 16 y flujos 100 subcasos; no contados aparte |
| Total comandos registrados | 218 |
| Gate | 31 PASA_LOCAL, 26 NO_EJECUTADO, PENDIENTE |
| CLI cloud y Terraform/OpenTofu | No disponibles/no ejecutados; no se verificaron ejemplos CLI ni HCL |

Archivos: [regresión](fixtures/regresion.txt), [resultados de demos y clases](fixtures/resultados-locales.json), [comandos y salidas completas](fixtures/comandos-verificados.json). Reproducibilidad: desde este directorio, con entorno de aula y dependencias disponibles:

~~~bash
python3 -B -m unittest discover -s tests -p test_cloud23.py -v
python3 -B codigo/gate.py
~~~

La criptografía AES-GCM/Ed25519/HMAC usa biblioteca local con claves efímeras. El backup SQLite se materializa en directorio temporal y se restaura en memoria. State local usa SQLite/CAS, no backend Terraform. Cálculos de IP utilizan biblioteca estándar. Hash chain y checkpoint son locales, sin servicio de log. IAM, red, KMS, URL delegada, WORM, federation, HA/failover, auditoría proveedor, presupuesto y autorización de cambios contienen simulaciones/contratos, no implementaciones certificadas. HCL y CLI son referencias sin ejecutar. No se validó sintaxis de HCL, ni versiones de CLI ni características por región concreta. No prueba cumplimiento, HA real, recuperación de PostgreSQL/Odoo ni seguridad de activos reales. El repositorio no contiene dependencias vendorizadas ni version lock para despliegue; versiones verificadas se indican para reproducir el aula.
