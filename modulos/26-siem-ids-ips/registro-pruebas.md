# Registro técnico de ejecución — módulo 26

[Índice](README.md). Entorno local de curso, diciembre de 2026: Debian 13 (trixie), Linux 6.18.64 x86_64, Python 3.12.16, SQLite 3.55.0, OpenSSL 3.5.10, PyYAML 6.0.3. CLI jq, file, sha256sum disponibles (versiones y salidas H). 
- 33 mecanismos Python con demo independiente, 2 orquestadores (demo.py, gate.py); 33 laboratorios, 137 pruebas unitarias, todas OK. [Regresión](fixtures/regresion.txt).
- 69 invocaciones A: 33 demos, 33 clases, grupo de referencia, gate y suite. 137 invocaciones individuales B, con -k patrón de sufijo exacto y cada una ejecutó un test. 52 invocaciones adicionales H sobre fixtures/versiones. Total **258** invocaciones instrumentadas, no 258 pruebas distintas. [A](anexos/A-python-ejecutados.md), [B](anexos/B-regresion.md), [H](anexos/H-cli-ejecutados.md).
- [Resultados JSON de demos](fixtures/resultados-demos.json), [ejecución Python](fixtures/comandos-python.json), [salidas CLI](fixtures/comandos-cli.json).
- SQLite real en memoria (dedup/conflicto/consulta parametrizada/integridad/backup); modelo serial, no concurrencia de escritores, autenticación o aislamiento de motor. PCAP Ethernet IPv4 UDP creado offline y validado para perfil cerrado, 2 datagramas de marcador/control, checksum IP, archivo exclusivo temporal probado; no captura, transmisión ni disector real. JSON/YAML/XML validados sintácticamente, no por motores. 
- Integrador local sobre 9 entradas: 5 INSERTED, 1 DUPLICATE, 1 CONFLICT, 2 REJECTED; 4 filas a, 3 alertas candidatas en 2 grupos, 2 paquetes y marcador [true,false]. Fixture EVE propio no resultado de motor; no plataforma nativa.
- Gate **33/71 PASA_LOCAL**, **38 NO_EJECUTADO**, PENDIENTE. No se ejecutaron Suricata, Wazuh, OpenSearch, Filebeat, agents, dashboard, tcpdump/tshark, DLS, APIs, enrolamiento, logtest, configuración de red, cluster, backups nativos, restore nativo ni sensor live. IPS sólo tabletop. Ningún servidor real ni cuenta fue consultado.

Reproducir desde raíz módulo:
~~~bash
python3 -B -m unittest discover -s tests -p test_siem26.py -v
python3 -B codigo/integrador.py
python3 -B codigo/gate.py
~~~

Estado final de regresión tras corregir la prueba de cierre de conexiones SQLite: 137 OK. El primer intento de suite presentó error del fixture de test al cerrar una conexión dentro del context manager; se corrigió usando contextlib.closing y se reejecutó. Registro formal cuenta invocaciones finales comprobadas. Gate no habilita producción.
