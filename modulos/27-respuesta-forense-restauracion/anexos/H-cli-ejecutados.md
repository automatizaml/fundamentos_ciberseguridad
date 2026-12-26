# H. CLI ejecutada sobre fixtures propios

Todos los comandos se ejecutaron desde la raíz del módulo, exit 0; salida íntegra en [registro JSON](../fixtures/comandos-cli.json). No se inspeccionó ningún log/host/cuenta real. Salidas de tamaño y digest se refieren sólo a archivos versionados; no certifican procedencia. No ejecutar el grep sobre logs privados.

| # | Consulta | Propósito |
|---:|---|---|
| 1 | `python3 --version` | Versión intérprete |
| 2 | `openssl version` | Versión biblioteca CLI |
| 3 | `python3 -B -c 'import sqlite3; print(sqlite3.sqlite_version)'` | Versión motor real |
| 4 | `python3 -B -c 'import platform; print(platform.system(),platform.machine())'` | Plataforma |
| 5 | `sha256sum fixtures/bindings.json` | Huella de fixture conocido |
| 6 | `wc -c fixtures/bindings.json` | Longitud en bytes de fixture |
| 7 | `sha256sum fixtures/cloud.json` | Huella de fixture conocido |
| 8 | `wc -c fixtures/cloud.json` | Longitud en bytes de fixture |
| 9 | `sha256sum fixtures/config.json` | Huella de fixture conocido |
| 10 | `wc -c fixtures/config.json` | Longitud en bytes de fixture |
| 11 | `sha256sum fixtures/restore-events.json` | Huella de fixture conocido |
| 12 | `wc -c fixtures/restore-events.json` | Longitud en bytes de fixture |
| 13 | `sha256sum fixtures/integrador-resultado.json` | Huella de fixture conocido |
| 14 | `wc -c fixtures/integrador-resultado.json` | Longitud en bytes de fixture |
| 15 | `sha256sum fixtures/demos-observadas.json` | Huella de fixture conocido |
| 16 | `wc -c fixtures/demos-observadas.json` | Longitud en bytes de fixture |
| 17 | `sha256sum fixtures/gate-resultado.json` | Huella de fixture conocido |
| 18 | `wc -c fixtures/gate-resultado.json` | Longitud en bytes de fixture |
| 19 | `sha256sum fixtures/windows-event.xml` | Huella de fixture conocido |
| 20 | `wc -c fixtures/windows-event.xml` | Longitud en bytes de fixture |
| 21 | `sha256sum fixtures/document.txt` | Huella de fixture conocido |
| 22 | `wc -c fixtures/document.txt` | Longitud en bytes de fixture |
| 23 | `sha256sum fixtures/linux.txt` | Huella de fixture conocido |
| 24 | `wc -c fixtures/linux.txt` | Longitud en bytes de fixture |
| 25 | `sha256sum fixtures/incidente.jsonl` | Huella de fixture conocido |
| 26 | `wc -c fixtures/incidente.jsonl` | Longitud en bytes de fixture |
| 27 | `python3 -B -m json.tool fixtures/bindings.json` | Validar JSON de aula |
| 28 | `python3 -B -m json.tool fixtures/cloud.json` | Validar JSON de aula |
| 29 | `python3 -B -m json.tool fixtures/config.json` | Validar JSON de aula |
| 30 | `python3 -B -m json.tool fixtures/restore-events.json` | Validar JSON de aula |
| 31 | `python3 -B -m json.tool fixtures/integrador-resultado.json` | Validar JSON de aula |
| 32 | `python3 -B -m json.tool fixtures/gate-resultado.json` | Validar JSON de aula |
| 33 | `wc -l fixtures/incidente.jsonl` | Total de entradas de expediente |
| 34 | `wc -l fixtures/staging-ids.txt` | Verificaciones pendientes |
| 35 | `od -An -tx1 fixtures/document.txt` | Bytes en hexadecimal |
| 36 | `file fixtures/document.txt` | Tipo heurístico, no certeza |
| 37 | `file fixtures/windows-event.xml` | Tipo XML en fixture |
| 38 | `openssl dgst -sha256 fixtures/document.txt` | Contrastar digest con otra CLI |
| 39 | `grep -n LAB27 fixtures/linux.txt` | Líneas de log de formato de aula |
| 40 | `grep -n denied fixtures/incidente.jsonl` | Localizar texto literal, no parser |
| 41 | `python3 -B -c 'import json; print(json.load(open("fixtures/integrador-resultado.json"))["inputs"])'` | Conteo registrado |
| 42 | `python3 -B -c 'import json; d=json.load(open("fixtures/integrador-resultado.json"));print(d["inputs"]==sum(d[k] for k in ("new","duplicate","conflict","rejected")))'` | Reconciliar entradas |
| 43 | `python3 -B -c 'import xml.etree.ElementTree as E; print(E.parse("fixtures/windows-event.xml").getroot().tag)'` | Raíz de XML conocido |
| 44 | `python3 -B -c 'import hashlib; print(hashlib.sha256(open("fixtures/document.txt","rb").read()).hexdigest())'` | Contraste digest Python |
| 45 | `python3 -B -c 'from datetime import datetime;print(datetime.fromisoformat("2026-12-26T09:00:00-03:00").timestamp())'` | Epoch sintético |
| 46 | `python3 -B -c 'import json; print(json.load(open("fixtures/gate-resultado.json"))["state"])'` | Gate pendiente |
| 47 | `python3 -B -c 'import json; d=json.load(open("fixtures/gate-resultado.json"));print(d["local_pass"],d["staging_pending"])'` | Estado por categoría |
