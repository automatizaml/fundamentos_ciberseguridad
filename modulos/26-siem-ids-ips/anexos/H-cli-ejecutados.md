# Anexo H — 52 comandos adicionales realmente ejecutados

[Índice](../README.md). Desde raíz del módulo, datos sintéticos y utilidades locales. [Resultados completos](../fixtures/comandos-cli.json). jq se usa para categorías/SID, Python para flow_id exacto. XML/YAML no prueban motores.

| N.º | Área | Comando | Interpretación | Exit |
|---:|---|---|---|---:|
| 1 | Versiones | `python3 --version` | Intérprete | 0 |
| 2 | Versiones | `jq --version` | Parser | 0 |
| 3 | Versiones | `openssl version` | Hash CLI | 0 |
| 4 | Versiones | `file --version` | Identificación de fichero | 0 |
| 5 | Versiones | `sha256sum --version` | Utilidad GNU | 0 |
| 6 | Versiones | `python3 -B -c 'import sqlite3; print(sqlite3.sqlite_version)'` | Versión SQLite | 0 |
| 7 | Versiones | `python3 -B -c 'import yaml; print(yaml.__version__)'` | PyYAML | 0 |
| 8 | JSON | `jq -s 'length' fixtures/eve.jsonl` | Tres objetos | 0 |
| 9 | JSON | `jq -c 'select(.event_type=="alert")' fixtures/eve.jsonl` | Alerta EVE ficticia | 0 |
| 10 | JSON | `jq -c 'select(.event_type=="flow")' fixtures/eve.jsonl` | Flujo sintético | 0 |
| 11 | JSON | `jq -c 'select(.event_type=="stats")' fixtures/eve.jsonl` | Stats separado | 0 |
| 12 | JSON | `jq -s 'group_by(.event_type) \| map({type:.[0].event_type,n:length})' fixtures/eve.jsonl` | Conteos por tipo | 0 |
| 13 | JSON | `jq -r 'select(.event_type=="alert") \| .alert.signature_id' fixtures/eve.jsonl` | SID | 0 |
| 14 | JSON | `jq -r 'select(.event_type=="alert") \| .alert.action' fixtures/eve.jsonl` | Acción red | 0 |
| 15 | JSON | `jq -r 'select(.event_type=="alert") \| .alert.rev' fixtures/eve.jsonl` | Versión regla | 0 |
| 16 | JSON | `jq -c 'select(.event_type=="stats") \| .stats.capture' fixtures/eve.jsonl` | Contador bruto, no delta | 0 |
| 17 | JSON | `jq -r 'select(.event_type=="alert") \| .src_ip' fixtures/eve.jsonl` | Origen doc | 0 |
| 18 | JSON | `jq -r 'select(.event_type=="alert") \| .dest_ip' fixtures/eve.jsonl` | Destino doc | 0 |
| 19 | JSON | `jq -c '{event_type,timestamp}' fixtures/eve.jsonl` | Proyección mínima | 0 |
| 20 | JSON | `jq -s 'map(select(.event_type=="alert")) \| length' fixtures/eve.jsonl` | Número alertas | 0 |
| 21 | Wazuh fixture | `jq -r '.lab26.event' fixtures/wazuh-input.jsonl` | Evento JSON | 0 |
| 22 | Wazuh fixture | `jq -r '.lab26.result' fixtures/wazuh-input.jsonl` | Resultado | 0 |
| 23 | Wazuh fixture | `jq -c 'select(.lab26.result=="denied")' fixtures/wazuh-input.jsonl` | Positivos sintéticos, no motor | 0 |
| 24 | Wazuh fixture | `jq -c 'select(.lab26.result=="allowed")' fixtures/wazuh-input.jsonl` | Negativo | 0 |
| 25 | Wazuh fixture | `jq -s 'group_by(.lab26.actor) \| map({actor:.[0].lab26.actor,n:length})' fixtures/wazuh-input.jsonl` | Grupos por actor | 0 |
| 26 | Wazuh fixture | `grep '^LAB26 event=auth result=denied' fixtures/lab-text.txt` | Búsqueda literal de línea | 0 |
| 27 | XML | `python3 -B -c 'import xml.etree.ElementTree as E; print([(r.attrib["id"],r.attrib["level"]) for r in E.parse("referencia/wazuh-local-rules.xml").findall("rule")])'` | IDs y niveles | 0 |
| 28 | XML | `python3 -B -c 'import xml.etree.ElementTree as E; print([x.text for x in E.parse("referencia/wazuh-agent-localfile.xml").findall(".//location")])'` | Rutas de aula | 0 |
| 29 | XML | `python3 -B -c 'import xml.etree.ElementTree as E; print(E.parse("referencia/wazuh-fim.xml").find(".//directories").text)'` | FIM | 0 |
| 30 | YAML | `python3 -B -c 'import yaml; print(yaml.safe_load(open("referencia/suricata-eve-fragment.yaml"))["outputs"])'` | Parse YAML, no engine | 0 |
| 31 | Mapping | `jq '.template.mappings.dynamic' referencia/index-template.json` | Strict | 0 |
| 32 | Mapping | `jq '.template.mappings.properties \| keys' referencia/index-template.json` | Campos | 0 |
| 33 | Mapping | `jq '.template.settings' referencia/index-template.json` | Shards/réplicas aula | 0 |
| 34 | Mapping | `jq '.template.mappings.properties.flow_id' referencia/index-template.json` | Keyword | 0 |
| 35 | Query | `jq '.query.bool.filter' referencia/query-denied.json` | Filtros | 0 |
| 36 | Query | `jq '.aggs' referencia/query-denied.json` | Agregaciones | 0 |
| 37 | Query | `jq '.aggs.por_fuente.aggs.ultimo' referencia/query-health.json` | Máximo recibido | 0 |
| 38 | Roles | `jq '.roles["analyst-a"]' referencia/roles-matriz.json` | Modelo rol | 0 |
| 39 | Identidad | `python3 -B -c 'import json; print(str(json.loads(open("fixtures/eve.jsonl").readline())["flow_id"]))'` | Entero exacto | 0 |
| 40 | PCAP | `python3 -B -c 'import sys;sys.path.insert(0,"codigo");import pcap_aula as p;print(len(p.pcap()))'` | Longitud total | 0 |
| 41 | PCAP | `python3 -B -c 'import sys;sys.path.insert(0,"codigo");import pcap_aula as p;print(p.read(p.pcap()))'` | Dos payloads offline | 0 |
| 42 | PCAP | `python3 -B -c 'import sys,hashlib;sys.path.insert(0,"codigo");import pcap_aula as p;print(hashlib.sha256(p.pcap()).hexdigest())'` | Hash binario | 0 |
| 43 | PCAP | `python3 -B -c 'import sys;sys.path.insert(0,"codigo");import pcap_aula as p;print(bytes.fromhex(open("fixtures/pcap-aula.hex").read())==p.pcap())'` | Fixture hex exacto | 0 |
| 44 | PCAP | `python3 -B -c 'import sys;sys.path.insert(0,"codigo");import pcap_aula as p;print(p.checksum(p.frame(b"x")[14:34]))'` | Checksum IP | 0 |
| 45 | Hashes | `sha256sum referencia/suricata-lab.rules` | Integridad del archivo de regla | 0 |
| 46 | Hashes | `sha256sum referencia/wazuh-local-rules.xml` | Integridad XML | 0 |
| 47 | Hashes | `openssl dgst -sha256 fixtures/pcap-aula.hex` | Hash representación texto (distinto binario) | 0 |
| 48 | Gate | `jq '{gate,local,total}' fixtures/gate-resultado.json` | Estado | 0 |
| 49 | Gate | `jq '[.checks[] \| select(.=="NO_EJECUTADO")] \| length' fixtures/gate-resultado.json` | Pendientes | 0 |
| 50 | Integrador | `jq '.counts' fixtures/integrador-resultado.json` | Reconciliación | 0 |
| 51 | Integrador | `jq '.tenant_a_rows,.alerts,.groups' fixtures/integrador-resultado.json` | Resultados | 0 |
| 52 | Integrador | `jq -e '.marker==[true,false]' fixtures/integrador-resultado.json` | Positivo/negativo | 0 |
