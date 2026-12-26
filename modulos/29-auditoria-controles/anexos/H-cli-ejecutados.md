# H. CLI ejecutada sobre datos propios

28 invocaciones verificadas exit 0, sólo fixtures. [Salidas](../fixtures/comandos-cli.json).

| # | Comando | Interpretación |
|---:|---|---|
| 1 | `python3 --version` | Versión |
| 2 | `openssl version` | OpenSSL |
| 3 | `python3 -B -c 'import sqlite3; print(sqlite3.sqlite_version)'` | Motor real |
| 4 | `python3 -B -c 'import platform;print(platform.system(),platform.machine())'` | Plataforma |
| 5 | `sha256sum fixtures/caso.json` | Digest de fixture |
| 6 | `wc -c fixtures/caso.json` | Tamaño de fixture |
| 7 | `sha256sum fixtures/demos-observadas.json` | Digest de fixture |
| 8 | `wc -c fixtures/demos-observadas.json` | Tamaño de fixture |
| 9 | `sha256sum fixtures/integrador-resultado.json` | Digest de fixture |
| 10 | `wc -c fixtures/integrador-resultado.json` | Tamaño de fixture |
| 11 | `sha256sum fixtures/gate-resultado.json` | Digest de fixture |
| 12 | `wc -c fixtures/gate-resultado.json` | Tamaño de fixture |
| 13 | `sha256sum fixtures/staging-ids.txt` | Digest de fixture |
| 14 | `wc -c fixtures/staging-ids.txt` | Tamaño de fixture |
| 15 | `sha256sum fixtures/regresion.txt` | Digest de fixture |
| 16 | `wc -c fixtures/regresion.txt` | Tamaño de fixture |
| 17 | `python3 -B -m json.tool fixtures/caso.json` | JSON válido |
| 18 | `python3 -B -m json.tool fixtures/demos-observadas.json` | JSON válido |
| 19 | `python3 -B -m json.tool fixtures/integrador-resultado.json` | JSON válido |
| 20 | `python3 -B -m json.tool fixtures/gate-resultado.json` | JSON válido |
| 21 | `wc -l fixtures/staging-ids.txt` | Pendientes |
| 22 | `openssl dgst -sha256 fixtures/caso.json` | Contraste hash |
| 23 | `grep -n A29-02 fixtures/caso.json` | Localizar criterio ficticio |
| 24 | `python3 -B -c 'import json; print(json.load(open("fixtures/integrador-resultado.json"))["metrics"])'` | Métricas |
| 25 | `python3 -B -c 'print(1-.05**(1/30),1-.05**(1/100))'` | Límite unilateral |
| 26 | `python3 -B -c 'print(4/6,2/6,2/4)'` | Denominadores |
| 27 | `python3 -B -c 'import json; d=json.load(open("fixtures/gate-resultado.json")); print(d["local_pass"],d["staging_pending"],d["state"])'` | Gate |
| 28 | `python3 -B -c 'import json; print(json.load(open("fixtures/integrador-resultado.json"))["gate"])'` | Gate servicio |
