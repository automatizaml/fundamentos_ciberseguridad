# Anexo H — 56 comandos adicionales ejecutados sobre fixtures

[Índice](../README.md). Ningún acceso a logs del host, usuarios o servidores. Consulta de versiones no equivale a ejecución del servicio. YAML/JSON/XML parsing no valida semántica de motores.

| N.º | Área | Comando | Interpretación / objetivo | Código |
|---:|---|---|---|---|
| 1 | Versiones | `python3 --version` | Intérprete | 0 |
| 2 | Versiones | `jq --version` | Parser JSON | 0 |
| 3 | Versiones | `awk -W version` | AWK disponible | 0 |
| 4 | Versiones | `gzip --version` | Compresión | 0 |
| 5 | Versiones | `sha256sum --version` | Hash local | 0 |
| 6 | Versiones | `date --version` | Fecha GNU | 0 |
| 7 | Versiones | `journalctl --version` | Cliente journal; no lectura de registro | 0 |
| 8 | Versiones | `systemd-analyze --version` | Cliente systemd | 0 |
| 9 | Versiones | `curl --version` | Cliente HTTP; no conexión | 0 |
| 10 | Versiones | `openssl version` | Biblioteca/CLI | 0 |
| 11 | JSON | `jq -c . fixtures/aula-events.jsonl` | JSONL válido | 0 |
| 12 | JSON | `jq -s 'length' fixtures/aula-events.jsonl` | Cantidad de eventos | 0 |
| 13 | JSON | `jq -s 'map(.outcome)' fixtures/aula-events.jsonl` | Resultados | 0 |
| 14 | JSON | `jq -c 'select(.outcome=="denied")' fixtures/aula-events.jsonl` | Denegaciones sintéticas | 0 |
| 15 | JSON | `jq -c 'select(.outcome=="success")' fixtures/aula-events.jsonl` | Éxitos | 0 |
| 16 | JSON | `jq -c 'select(.outcome=="error")' fixtures/aula-events.jsonl` | Errores | 0 |
| 17 | JSON | `jq -r '.event_id' fixtures/aula-events.jsonl` | Identidades ficticias | 0 |
| 18 | JSON | `jq -r '.source' fixtures/aula-events.jsonl` | Fuente | 0 |
| 19 | JSON | `jq -r '.event_time' fixtures/aula-events.jsonl` | Hora origen UTC | 0 |
| 20 | JSON | `jq -r '.ingest_time' fixtures/aula-events.jsonl` | Hora recepción UTC | 0 |
| 21 | JSON | `jq -s 'group_by(.outcome) &#124; map({outcome:.[0].outcome,count:length})' fixtures/aula-events.jsonl` | Agrupación | 0 |
| 22 | JSON | `jq -s 'map(.event_id) &#124; unique &#124; length' fixtures/aula-events.jsonl` | Identidad distinta | 0 |
| 23 | JSON | `jq -s 'all(.[]; has("trace_id"))' fixtures/aula-events.jsonl` | Cobertura campo | 0 |
| 24 | JSON | `jq -s 'all(.[]; (.event_time &#124; endswith("Z")))' fixtures/aula-events.jsonl` | Contrato UTC | 0 |
| 25 | JSON | `jq -c '{source,action,outcome}' fixtures/aula-events.jsonl` | Proyección segura | 0 |
| 26 | JSON | `jq -s 'map(select(.outcome=="denied")) &#124; length' fixtures/aula-events.jsonl` | Conteo | 0 |
| 27 | JSON | `jq -s 'sort_by(.event_time,.event_id) &#124; map(.event_id)' fixtures/aula-events.jsonl` | Orden con desempate de fixture | 0 |
| 28 | JSON | `jq -s 'map(keys) &#124; unique &#124; length' fixtures/aula-events.jsonl` | Uniformidad de esquema | 0 |
| 29 | JSON | `jq -s 'map(.source) &#124; unique' fixtures/aula-events.jsonl` | Dominios | 0 |
| 30 | Texto | `wc -l fixtures/aula-events.jsonl` | Líneas | 0 |
| 31 | Texto | `wc -c fixtures/aula-events.jsonl` | Bytes | 0 |
| 32 | Texto | `head -n 1 fixtures/aula-events.jsonl` | Primer evento | 0 |
| 33 | Texto | `tail -n 1 fixtures/aula-events.jsonl` | Último evento | 0 |
| 34 | Texto | `grep -c '"outcome":"denied"' fixtures/aula-events.jsonl` | Conteo substring limitado | 0 |
| 35 | Texto | `grep -c '^#' fixtures/aula-metrics.txt` | Líneas metadata | 0 |
| 36 | Texto | `grep '^aula_requests_total' fixtures/aula-metrics.txt` | Muestras | 0 |
| 37 | Texto | `awk '/^aula_requests_total/{s+=$2} END {print s}' fixtures/aula-metrics.txt` | Suma sólo perfil fijo | 0 |
| 38 | Texto | `awk '/^aula_requests_total/{n++} END {print n}' fixtures/aula-metrics.txt` | Cantidad de series | 0 |
| 39 | Texto | `wc -l fixtures/aula-metrics.txt` | Líneas de exposición | 0 |
| 40 | Hash | `sha256sum fixtures/aula-events.jsonl` | Integridad registro sintético | 0 |
| 41 | Hash | `sha256sum fixtures/aula-metrics.txt` | Integridad exposición | 0 |
| 42 | Hash | `openssl dgst -sha256 fixtures/aula-events.jsonl` | Contraste SHA256 | 0 |
| 43 | Tiempo | `date -u -d '2026-12-22T07:00:00-03:00' '+%Y-%m-%dT%H:%M:%SZ'` | Normalización UTC | 0 |
| 44 | Tiempo | `date -u -d '2026-12-22T10:00:00Z' +%s` | Epoch | 0 |
| 45 | Config | `jq -e '.panels &#124; length == 4' referencia/grafana/dashboard.json` | Estructura cuatro paneles | 0 |
| 46 | Config | `jq -r '.panels[].title' referencia/grafana/dashboard.json` | Nombres | 0 |
| 47 | Config | `jq -r '.panels[].targets[].expr' referencia/grafana/dashboard.json` | Consultas sin ejecutar | 0 |
| 48 | Config | `jq -r '.panels[].datasource.uid' referencia/grafana/dashboard.json` | UID ficticio | 0 |
| 49 | Config | `python3 -B -c 'import yaml; print(list(yaml.safe_load(open("referencia/prometheus/prometheus.yml"))))'` | Parsing YAML, no promtool | 0 |
| 50 | Config | `python3 -B -c 'import yaml; print(len(yaml.safe_load(open("referencia/prometheus/rules.yml"))["groups"][0]["rules"]))'` | Cantidad de rules, no engine | 0 |
| 51 | Config | `python3 -B -c 'import yaml; print(len(yaml.safe_load(open("referencia/prometheus/rules-test.yml"))["tests"]))'` | Cantidad de escenarios YAML | 0 |
| 52 | Config | `python3 -B -c 'import yaml; print(yaml.safe_load(open("referencia/prometheus/alertmanager.yml"))["route"]["receiver"])'` | Receiver vacío | 0 |
| 53 | Config | `python3 -B -c 'import yaml; print(yaml.safe_load(open("referencia/loki/config.yml"))["server"]["http_listen_address"])'` | Loopback | 0 |
| 54 | Config | `python3 -B -c 'import yaml; print(list(yaml.safe_load(open("referencia/otel/collector.yml"))["service"]["pipelines"]))'` | Pipeline declarado | 0 |
| 55 | Config | `python3 -B -c 'import yaml; print(yaml.safe_load(open("referencia/sigma/aula.yml"))["detection"]["condition"])'` | Condición declarada | 0 |
| 56 | Config | `python3 -B -c 'import xml.etree.ElementTree as E; print(E.parse("referencia/wazuh/rules-aula.xml").getroot().tag)'` | XML bien formado, no Wazuh | 0 |

[Salidas exactas (JSON)](../fixtures/consultas-locales.json).
