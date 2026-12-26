# Registro de ejecución

[Índice](README.md). Ejecución en entorno local de curso, diciembre de 2026.

- Debian 13, Linux 6.18.64 x86_64; Python 3.12.16; SQLite 3.55.0; OpenSSL 3.5.10.
- 32 programas originales (31 mecanismos y un gate); 173 pruebas unitarias aprobadas. Véase [regresión](fixtures/regresion.txt).
- 65 invocaciones Python registradas en [A](anexos/A-comandos-ejecutados.md) (32 demos, 32 grupos y suite completa) y 173 invocaciones individuales en [B](anexos/B-regresion.md); 51 invocaciones adicionales de utilidades y consultas sobre fixtures/versiones en [H](anexos/H-comandos-fixtures.md). Total 289 invocaciones instrumentadas; no son 289 pruebas distintas.
- [Salidas](fixtures/comandos-verificados.json), [resultados de demos](fixtures/resultados-locales.json), [consultas adicionales](fixtures/consultas-locales.json).
- SQLite local real, actualizaciones condicionadas, dos conexiones en reclamación secuencial (no benchmark concurrente), consultas parametrizadas sobre fixture, JSON/JSONL, SHA-256 y manifiesto de archivos propios. Los flujos, scoring, reglas y modelos de políticas son didácticos.
- Gate: 31/64 PASA_LOCAL, 33 NO_EJECUTADO, PENDIENTE. No realizó acciones de respuesta externas ni pruebas con un motor EDR/XDR, Wazuh, osquery, Sysmon, Sigma, YARA, MISP, OpenCTI, validador STIX completo, API TAXII o proveedor cloud.
- Las referencias de comandos no acreditan que una plataforma esté instalada o configurada. Los ejemplos de STIX/TAXII son perfiles de aula offline, no implementación conforme completa.

Reproducir desde la raíz del módulo:

~~~bash
python3 -B -m unittest discover -s tests -p test_soc25.py -v
python3 -B codigo/gate.py
~~~

Registrar versión y resultado propio. No usar el gate como autorización de producción.
