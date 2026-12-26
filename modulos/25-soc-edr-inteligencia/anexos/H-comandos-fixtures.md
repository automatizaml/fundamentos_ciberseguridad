# Anexo H — 51 comandos adicionales ejecutados sobre fixtures

[Índice](../README.md). Python/JSON/CLI local, ningún servicio, red, inventario o log real. Validación YAML no equivale a Sigma backend; grep no equivale a YARA.

| N.º | Área | Comando | Interpretación | Código |
|---:|---|---|---|---|
| 1 | Versiones | `python3 --version` | Intérprete | 0 |
| 2 | Versiones | `jq --version` | Parser | 0 |
| 3 | Versiones | `openssl version` | Biblioteca/CLI | 0 |
| 4 | Versiones | `sha256sum --version` | Hash local | 0 |
| 5 | Versiones | `date --version` | Fecha GNU | 0 |
| 6 | Versiones | `awk -W version` | AWK | 0 |
| 7 | Eventos | `jq -c . fixtures/autorizacion.jsonl` | JSONL válido | 0 |
| 8 | Eventos | `jq -s 'length' fixtures/autorizacion.jsonl` | Conteo | 0 |
| 9 | Eventos | `jq -c 'select(.tenant=="ta")' fixtures/autorizacion.jsonl` | Scope fixture | 0 |
| 10 | Eventos | `jq -c 'select(.result=="unexpected_allow")' fixtures/autorizacion.jsonl` | Resultado de revisión | 0 |
| 11 | Eventos | `jq -c 'select(.tenant=="ta" and .kind=="authorization" and .result=="unexpected_allow")' fixtures/autorizacion.jsonl` | Predicado completo | 0 |
| 12 | Eventos | `jq -r '.id' fixtures/autorizacion.jsonl` | ID sintético | 0 |
| 13 | Eventos | `jq -s 'map(.id) &#124; unique &#124; length' fixtures/autorizacion.jsonl` | Unicidad | 0 |
| 14 | Eventos | `jq -s 'group_by(.tenant) &#124; map({tenant:.[0].tenant,count:length})' fixtures/autorizacion.jsonl` | Conteo por tenant ficticio | 0 |
| 15 | Eventos | `jq -s 'group_by(.result) &#124; map({result:.[0].result,count:length})' fixtures/autorizacion.jsonl` | Resultados | 0 |
| 16 | Eventos | `jq -s 'all(.[]; has("kind") and has("result"))' fixtures/autorizacion.jsonl` | Cobertura campos | 0 |
| 17 | Eventos | `jq -c '{id,kind,result}' fixtures/autorizacion.jsonl` | Proyección | 0 |
| 18 | Eventos | `wc -l fixtures/autorizacion.jsonl` | Líneas | 0 |
| 19 | Eventos | `grep -c 'expected_deny' fixtures/autorizacion.jsonl` | Control negativo | 0 |
| 20 | Hunting | `jq -r '.[].action' fixtures/hunting.json` | Acciones ficticias | 0 |
| 21 | Hunting | `jq '[.[] &#124; select(.tenant=="tenant-a")] &#124; length' fixtures/hunting.json` | Número de tenant-a | 0 |
| 22 | Hunting | `jq '[.[] &#124; select(.time>=100 and .time<140)] &#124; length' fixtures/hunting.json` | Ventana medio abierta | 0 |
| 23 | Hunting | `jq 'group_by(.outcome) &#124; map({outcome:.[0].outcome,count:length})' fixtures/hunting.json` | Agregación | 0 |
| 24 | Proceso | `jq 'length' fixtures/procesos.json` | Cantidad de filas | 0 |
| 25 | Proceso | `jq -r '.[]&#124;[.host,.boot,.id,.parent,.pid]&#124;@tsv' fixtures/procesos.json` | Metadatos ficticios | 0 |
| 26 | Proceso | `jq '[.[]&#124;select(.pid==10)]&#124;length' fixtures/procesos.json` | PID reutilizado | 0 |
| 27 | Proceso | `jq '[.[]&#124;select(.parent==null)]&#124;length' fixtures/procesos.json` | Raíces | 0 |
| 28 | Proceso | `jq -r '.[].id' fixtures/procesos.json` | Refs | 0 |
| 29 | Correlación | `jq -e '.[0].tenant==.[1].tenant' fixtures/correlacion.json` | Tenant igual en fixture | 0 |
| 30 | Correlación | `jq '.[1].t-.[0].t' fixtures/correlacion.json` | Delta | 0 |
| 31 | CTI | `jq -r '.type,.spec_version' fixtures/indicator-aula.json` | Tipo y versión | 0 |
| 32 | CTI | `jq -r '.pattern' fixtures/indicator-aula.json` | Patrón cerrado | 0 |
| 33 | CTI | `jq -r '.valid_from,.valid_until' fixtures/indicator-aula.json` | Ventana temporal | 0 |
| 34 | CTI | `jq -e '.revoked == false' fixtures/indicator-aula.json` | No revocado fixture | 0 |
| 35 | CTI | `jq -r '.start.next' fixtures/taxii-paginas.json` | Cursor simulado | 0 |
| 36 | CTI | `jq -e '.p2.more==false' fixtures/taxii-paginas.json` | Final página | 0 |
| 37 | CTI | `jq '.p2.objects&#124;length' fixtures/taxii-paginas.json` | Filas | 0 |
| 38 | CTI | `jq -r '.mode,.marking' referencia/cti/politica.json` | Modo offline | 0 |
| 39 | CTI | `jq -e '.external_export==false' referencia/cti/politica.json` | No exportar | 0 |
| 40 | Hash | `sha256sum fixtures/documento-aula.txt` | Huella del texto local | 0 |
| 41 | Hash | `openssl dgst -sha256 fixtures/documento-aula.txt` | Contraste SHA256 | 0 |
| 42 | Hash | `wc -c fixtures/documento-aula.txt` | Bytes | 0 |
| 43 | Regla | `grep -F 'AULA25_CONTROL_POSITIVO' fixtures/texto-regla.txt` | Match texto simple, no YARA | 0 |
| 44 | Regla | `grep -F 'AULA25_CONTROL_NEGATIVO' fixtures/texto-negativo.txt` | Negativo de YARA (marcador distinto) | 0 |
| 45 | Regla | `python3 -B -c 'import yaml; print(yaml.safe_load(open("referencia/reglas/autorizacion.yml"))["detection"]["selection"])'` | Parsing YAML no Sigma backend | 0 |
| 46 | Regla | `python3 -B -c 'import yaml; print(yaml.safe_load(open("referencia/reglas/autorizacion.yml"))["detection"]["condition"])'` | Condición | 0 |
| 47 | SOAR | `jq -e '.mode=="DRY_RUN_ONLY"' referencia/soar/propuesta.json` | Modo propuesto | 0 |
| 48 | SOAR | `jq -e '.approved_by!=.requested_by' referencia/soar/propuesta.json` | Separación ficticia | 0 |
| 49 | SOAR | `jq -r '.status,.kind' referencia/soar/propuesta.json` | Estado, no acción | 0 |
| 50 | Tiempo | `date -u -d '2026-12-25T07:00:00-03:00' '+%Y-%m-%dT%H:%M:%SZ'` | UTC | 0 |
| 51 | Tiempo | `date -u -d '2026-12-25T10:00:00Z' +%s` | Epoch | 0 |

[Salidas exactas (JSON)](../fixtures/consultas-locales.json).
