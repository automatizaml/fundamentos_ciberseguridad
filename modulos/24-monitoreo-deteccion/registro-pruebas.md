# Registro reproducible de pruebas

[Índice](README.md). Fecha de elaboración 22-12-2026. Entorno Linux 6.18.64 x86_64, Debian 13 (trixie), Python 3.12.16, SQLite 3.55.0, OpenSSL 3.5.10, PyYAML 6.0.3. No root ni instalación. No servicios externos, red ni datos reales. No se leen los registros del host; proc.py sólo /proc/self/status y tiempos propios. Consultas de versión de CLI no equivalen a operación de daemon.

| Categoría | Resultado |
|---|---|
| Demos Python | 32/32 código 0 |
| Clases de regresión | 32/32 código 0 |
| Suite consolidada | 176 pruebas OK |
| Métodos individualmente | 176/176 código 0 |
| Comandos Python registrados | 241 |
| Comandos adicionales sobre fixtures / versiones | 56 código 0 |
| Total | 297 comandos (incluye reejecución individual de pruebas) |
| Gate | 31 PASA_LOCAL, 32 NO_EJECUTADO, PENDIENTE |
| Daemons/CLI de plataformas | No disponibles/no ejecutados |

[Regresión](fixtures/regresion.txt) · [Python comandos y salidas](fixtures/comandos-verificados.json) · [Demos y clases](fixtures/resultados-locales.json) · [Consultas fixtures](fixtures/consultas-locales.json).

~~~bash
python3 -B -m unittest discover -s tests -p test_monitor24.py -v
python3 -B codigo/gate.py
~~~

Pruebas reales: JSON y parsing acotado, HMAC SHA256 efímera, rotación rename/inodes, SQLite cola/reopen y consulta memoria, cadena SHA256 con checkpoint simulado, FIM de dos archivos propios, /proc/self y tiempo monotónico, texto de métricas de perfil cerrado, YAML/JSON/XML parsing y utilidades locales. Los demás mecanismos son modelos. No Prometheus/promtool, Grafana, Loki/logcli, Alloy, OTel/Tempo, Wazuh, auditd, systemd journal real, Docker, PostgreSQL, Windows, SQL Server, Suricata, Zeek, Slack/email/alertas reales. Los perfiles referencia no son stack operativo, no validación de gramática de motor. Sin pruebas de carga, HA, seguridad de tenants, TLS real, captura red ni instalación. No se verificó costo ni residencia en proveedor. Todas las claves HMAC de demo efímeras y valores de actor/tenant ficticios. Las salidas de directorio /proc se reducen a booleanos propios.
