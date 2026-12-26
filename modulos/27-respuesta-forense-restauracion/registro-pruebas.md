# Registro de verificación — 26-12-2026

Entorno observado: Debian 13 Linux 6.18.64 x86_64, Python 3.12.16, SQLite 3.55.0 (módulo Python), OpenSSL 3.5.10. Biblioteca estándar; sin red, privilegios ni servicios externos. No se dispuso de motores PostgreSQL, SQL Server, Docker, Wazuh o fuentes EVTX/journal de aula nativas. No se afirma validación de consultas de plataforma.

| Recurso | Resultado observado |
|---|---|
| 33 demos | Salidas registradas en [JSON](fixtures/demos-observadas.json) |
| 33 clases y 133 tests individuales | 133/133; cada selector individual ejecutó exactamente una prueba |
| Suite | 133 aprobadas, exit 0 |
| Gate | 33 PASA_LOCAL, 38 NO_EJECUTADO, PENDIENTE |
| CLI de archivos propios | 47 invocaciones, exit 0 |
| Total directo | 33 + 33 + 133 + 1 suite + 1 gate + 47 = 248; se excluyen ejecuciones internas/repeticiones de desarrollo |

Evidencia: [regresión](fixtures/regresion.txt), [integrador](fixtures/integrador-resultado.json), [demos](fixtures/demos-observadas.json), [comandos Python](fixtures/comandos-python.json), [CLI](fixtures/comandos-cli.json), [gate](fixtures/gate-resultado.json). No contiene datos de producción. Resultados con duración o digest físico pueden variar según versión. El gate compara comportamiento, no acredita seguridad del proyecto ni exactitud de un sistema real. Para SQLite en disco se compara digest con archivo real en una prueba independiente.

## Límites
SHA y HMAC locales, cadena hash con head de referencia, copia exclusiva de bytes sintéticos, imagen binaria inventada, TAR de miembros limitados sin extracción, metadatos de temporales, parsers de fixtures cerrados, backup real SQLite entre conexiones, rollback SQLite, restauración a archivos nuevos. Ningún dispositivo, proceso, kernel ajeno, credencial, archivo de nómina, correo, captura o acción operativa. PostgreSQL/SQL Server y restore de SaaS son procedimientos de referencia no ejecutados. Gates HOLD/PENDIENTE se mantienen hasta evidencia adicional.
