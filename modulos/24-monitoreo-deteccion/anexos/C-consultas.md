# Anexo C — Catálogo de 138 consultas, expresiones y preflight NO ejecutados

[Índice](../README.md) · [Referencias](../../../docs/referencias.md).

Estas referencias no prueban funcionamiento de binario, flags, consulta, regla ni infraestructura. Aplicar uno a uno exclusivamente en entorno propio desechable expresamente autorizado, con fuentes sintéticas. Antes de consultar, confirmar cuenta, contexto, proyecto, host, versión, rutas y permisos; los identificadores AULA_CONTAINER, PID y archivos aula son marcadores. Las URLs loopback corresponden a endpoints reservados hipotéticos de un sandbox que se deberá configurar con autorización; no hay listener en este curso. No ejecutar si el puerto sirve a otro servicio. No usar consultas de logs del host real, secretos ni muestras de usuarios. Aunque sean lecturas, pueden requerir privilegios, registrar acciones, exponer topología o consumir CPU. Limitar ventana, cantidad y permisos; redactar resultados. Consultas psql sólo si contexto/host/rol propios inequívocos y extensión disponible; no otorgar privilegios. PowerShell requiere equipo Windows de aula. En caso de salida vacía, distinguir ausencia, permisos, rango y fuente. No comandos de cambio global, instalación, captura, escaneo, reinicio, apply ni borrado. Los preflight usan únicamente archivos propios revisados; no ejecutar desde proyecto real. Para catálogos verificados localmente consulta anexos A/B/H.

| N.º | Área | Comando orientativo | Resultado / interpretación esperada |
|---:|---|---|---|
| 1 | Linux | `journalctl --help` | Opciones disponibles |
| 2 | Linux | `journalctl --list-boots --no-pager` | Boot IDs, no persistencia garantizada |
| 3 | Linux | `journalctl --disk-usage` | Uso journal |
| 4 | Linux | `journalctl -u aula-api.service -n 20 --no-pager` | Service y rango limitado (datos sensibles) |
| 5 | Linux | `journalctl -u aula-api.service -p warning -n 20 --no-pager` | Severidad warning y más grave |
| 6 | Linux | `journalctl -u aula-api.service --since '2026-12-22 10:00:00 UTC' --until '2026-12-22 10:05:00 UTC' -o json --no-pager` | Ventana aula JSON |
| 7 | Linux | `journalctl -u aula-api.service -n 1 -o json-pretty --no-pager` | Campos una entrada |
| 8 | Linux | `journalctl -u aula-api.service -b -n 20 --no-pager` | Boot actual |
| 9 | Linux | `journalctl -u aula-api.service -b -1 -n 20 --no-pager` | Boot anterior si conservado |
| 10 | Linux | `journalctl -u aula-api.service -n 1 --show-cursor --no-pager` | Cursor opaco |
| 11 | Linux | `journalctl --directory=./journal-aula --verify` | Integridad de archivo aula, no autenticidad general |
| 12 | Linux | `systemctl show aula-api.service -p ActiveState -p SubState -p NRestarts` | Estado y reinicios |
| 13 | Linux | `systemctl show aula-api.service -p ExecMainStatus -p ExecMainCode` | Exit code |
| 14 | Linux | `systemctl show aula-api.service -p MemoryCurrent -p CPUUsageNSec` | Métricas unidad si disponibles |
| 15 | Linux | `systemctl status aula-api.service --no-pager -n 5` | Estado; puede incluir logs sensibles |
| 16 | Linux | `systemd-analyze verify ./aula-api.service` | Preflight unit ficticia |
| 17 | Linux | `timedatectl show -p NTPSynchronized -p Timezone` | Sincronización y zona, no offset |
| 18 | Linux | `chronyc tracking` | Offset y dispersión |
| 19 | Linux | `chronyc sources -v` | Fuentes y estado |
| 20 | Linux | `chronyc sourcestats -v` | Estadísticas de fuentes |
| 21 | Linux | `chronyc activity` | Fuentes operativas |
| 22 | Linux | `chronyc ntpdata` | Metadatos de fuentes autorizadas |
| 23 | Linux | `df -h ./aula-data` | Espacio disponible |
| 24 | Linux | `df -i ./aula-data` | Inodes |
| 25 | Linux | `du -sh ./aula-data` | Espacio directorio aula |
| 26 | Linux | `stat ./aula-events.jsonl` | Metadata/inode |
| 27 | Linux | `ls -li ./aula-events.jsonl` | Inode |
| 28 | Linux | `lsof ./aula-events.jsonl` | Descriptor abierto; permiso/privacidad |
| 29 | Linux | `logrotate -d ./logrotate-aula.conf` | Debug config descartable sin rotar |
| 30 | Linux | `auditctl -s` | Estado auditd, posible privilegio |
| 31 | Linux | `ausearch -m USER_AUTH -ts today -te now --raw` | Eventos de aula autorizada, no datos reales |
| 32 | Linux | `vmstat 1 3` | Muestra breve CPU/memory/IO en aula |
| 33 | Linux | `iostat -xz 1 3` | Latencia/IO por dispositivo de aula |
| 34 | Linux | `free -m` | Memoria agregada |
| 35 | Linux | `ss -lnt` | Listeners propios, revisar exposición |
| 36 | Linux | `ps -p PID -o pid,pcpu,pmem,etime` | Proceso aula, sin args |
| 37 | Linux | `find ./aula-data -maxdepth 1 -type f -printf '%f %s\n'` | Inventario directorio fixture |
| 38 | Docker | `docker version` | Cliente y daemon contexto aula |
| 39 | Docker | `docker context show` | Confirmar contexto, detener si ambiguo |
| 40 | Docker | `docker compose version` | Plugin |
| 41 | Docker | `docker compose -f compose-aula.yml -p aula24 config --services` | Servicios previstos, no variables secretas |
| 42 | Docker | `docker compose -f compose-aula.yml -p aula24 ps --status running` | Estado proyecto aula |
| 43 | Docker | `docker compose -f compose-aula.yml -p aula24 logs --since 5m --tail 20 api` | Logs limitados servicio propio |
| 44 | Docker | `docker inspect --format '{{.State.Status}} {{.RestartCount}}' AULA_CONTAINER` | Estado y reinicios |
| 45 | Docker | `docker inspect --format '{{.State.OOMKilled}} {{.State.ExitCode}}' AULA_CONTAINER` | OOM y exit |
| 46 | Docker | `docker inspect --format '{{.HostConfig.LogConfig.Type}}' AULA_CONTAINER` | Driver log |
| 47 | Docker | `docker inspect --format '{{.HostConfig.Memory}}' AULA_CONTAINER` | Límite bytes |
| 48 | Docker | `docker stats --no-stream --format '{{.Name}} {{.CPUPerc}} {{.MemUsage}}' AULA_CONTAINER` | Snapshot recursos |
| 49 | Docker | `docker logs --since 5m --tail 20 AULA_CONTAINER` | Diagnóstico del driver |
| 50 | Docker | `docker events --since '2026-12-22T10:00:00Z' --until '2026-12-22T10:05:00Z' --filter container=AULA_CONTAINER` | Ventana eventos aula |
| 51 | Nginx | `nginx -v` | Versión |
| 52 | Nginx | `nginx -V` | Módulos compilados |
| 53 | Nginx | `nginx -t -c /ruta/propia/nginx-aula.conf` | Preflight config propia, puede abrir archivos |
| 54 | PostgreSQL | `psql --version` | Versión cliente |
| 55 | PostgreSQL | `psql -X --dbname=aula24 --command='SELECT current_database();'` | Confirmar DB de aula (contexto local autorizado) |
| 56 | PostgreSQL | `psql -X --dbname=aula24 --command='SHOW server_version;'` | Versión servidor de aula |
| 57 | PostgreSQL | `psql -X --dbname=aula24 --command='SHOW log_destination;'` | Destino de logs |
| 58 | PostgreSQL | `psql -X --dbname=aula24 --command='SHOW logging_collector;'` | Collector |
| 59 | PostgreSQL | `psql -X --dbname=aula24 --command='SHOW log_min_duration_statement;'` | Umbral y riesgo |
| 60 | PostgreSQL | `psql -X --dbname=aula24 --command='SELECT numbackends,xact_commit,xact_rollback FROM pg_stat_database WHERE datname=current_database();'` | Agregados transacciones |
| 61 | PostgreSQL | `psql -X --dbname=aula24 --command='SELECT state,count(*) FROM pg_stat_activity WHERE datname=current_database() GROUP BY state;'` | Actividades agregadas |
| 62 | PostgreSQL | `psql -X --dbname=aula24 --command='SELECT wait_event_type,count(*) FROM pg_stat_activity WHERE datname=current_database() GROUP BY wait_event_type;'` | Espera agregada |
| 63 | PostgreSQL | `psql -X --dbname=aula24 --command='SELECT mode,granted,count(*) FROM pg_locks GROUP BY mode,granted;'` | Locks agregados sandbox aislado |
| 64 | PostgreSQL | `psql -X --dbname=aula24 --command='SELECT sum(calls),sum(total_exec_time) FROM pg_stat_statements WHERE dbid=(SELECT oid FROM pg_database WHERE datname=current_database());'` | Agregados ext instalada previamente |
| 65 | PostgreSQL | `psql -X --dbname=aula24 --command='SELECT pg_is_in_recovery();'` | Rol recuperación |
| 66 | PostgreSQL | `psql -X --dbname=aula24 --command='SELECT pg_database_size(current_database());'` | Tamaño DB |
| 67 | Prometheus | `prometheus --version` | Versión binario |
| 68 | Prometheus | `promtool --version` | Versión validador |
| 69 | Prometheus | `promtool check --help` | Flags por versión |
| 70 | Prometheus | `promtool check config prometheus.yml` | Preflight en referencia/prometheus |
| 71 | Prometheus | `promtool check rules rules.yml` | Validación reglas |
| 72 | Prometheus | `promtool test rules rules-test.yml` | Escenarios positivos y negativos |
| 73 | Prometheus | `promtool check metrics < ../../fixtures/aula-metrics.txt` | Formato exposición |
| 74 | Prometheus | `promtool query instant --help` | Sintaxis consultas |
| 75 | Prometheus | `promtool query instant http://127.0.0.1:19090 'up{job="aula-api"}'` | Estado del scrape de aula |
| 76 | Prometheus | `promtool query instant http://127.0.0.1:19090 'absent(up{job="aula-api"})'` | Ausencia |
| 77 | Prometheus | `promtool query instant http://127.0.0.1:19090 'sum(rate(aula_requests_total[5m]))'` | Tasa total |
| 78 | Prometheus | `promtool query instant http://127.0.0.1:19090 'sum by(outcome)(rate(aula_requests_total[5m]))'` | Tasa por resultado |
| 79 | Prometheus | `promtool query instant http://127.0.0.1:19090 'sum(increase(aula_requests_total[1h]))'` | Incremento estimado |
| 80 | Prometheus | `promtool query instant http://127.0.0.1:19090 'resets(aula_requests_total[1h])'` | Resets observados |
| 81 | Prometheus | `promtool query instant http://127.0.0.1:19090 'count(aula_requests_total)'` | Cantidad series actuales |
| 82 | Prometheus | `promtool query instant http://127.0.0.1:19090 'sum(rate(aula_requests_total{outcome="error"}[5m])) / sum(rate(aula_requests_total[5m]))'` | Ratio no ponderar mal |
| 83 | Prometheus | `promtool query instant http://127.0.0.1:19090 'histogram_quantile(0.95,sum by(le)(rate(aula_duration_seconds_bucket[5m])))'` | p95 si existe histogram |
| 84 | Prometheus | `promtool query instant http://127.0.0.1:19090 'count by(job)(up)'` | Targets por job |
| 85 | Prometheus | `curl --max-time 3 -fsS http://127.0.0.1:19090/-/ready` | Readiness aula |
| 86 | Prometheus | `curl --max-time 3 -fsS http://127.0.0.1:19090/-/healthy` | Health aula |
| 87 | Prometheus | `curl --max-time 3 -fsS http://127.0.0.1:19090/api/v1/rules` | Reglas, no publicar |
| 88 | Prometheus | `curl --max-time 3 -fsS http://127.0.0.1:19090/api/v1/targets` | Targets, topología sensible |
| 89 | Prometheus | `curl --max-time 3 -fsSG --data-urlencode 'query=up{job="aula-api"}' http://127.0.0.1:19090/api/v1/query` | Query API |
| 90 | Prometheus | `curl --max-time 3 -fsSG --data-urlencode 'query=up{job="aula-api"}' --data-urlencode 'start=2026-12-22T10:00:00Z' --data-urlencode 'end=2026-12-22T10:05:00Z' --data-urlencode 'step=15s' http://127.0.0.1:19090/api/v1/query_range` | Rango fijo aula |
| 91 | Alertmanager | `alertmanager --version` | Versión |
| 92 | Alertmanager | `amtool --version` | Versión cliente |
| 93 | Alertmanager | `amtool check-config alertmanager.yml` | Preflight routing |
| 94 | Alertmanager | `amtool alert query --alertmanager.url=http://127.0.0.1:19093 alertname=AulaTargetDown` | Alertas aula |
| 95 | Alertmanager | `amtool silence query --alertmanager.url=http://127.0.0.1:19093` | Silencios de aula, no modificar |
| 96 | Alertmanager | `curl --max-time 3 -fsS http://127.0.0.1:19093/-/ready` | Readiness |
| 97 | Grafana | `grafana --version` | Versión según packaging |
| 98 | Grafana | `curl --max-time 3 -fsS http://127.0.0.1:13000/api/health` | Salud de aula, no login |
| 99 | Loki | `loki --version` | Versión |
| 100 | Loki | `loki -help` | Flags de versión |
| 101 | Loki | `loki -config.file=config.yml -verify-config=true` | Preflight, verificar flag en binario |
| 102 | Loki | `logcli --version` | Versión |
| 103 | Loki | `logcli query --help` | Sintaxis |
| 104 | Loki | `logcli --addr=http://127.0.0.1:13100 query --since=5m --limit=20 '{env="lab",service="api"}'` | Logs fixture |
| 105 | Loki | `logcli --addr=http://127.0.0.1:13100 query --since=5m --limit=20 '{env="lab",service="api"} &#124;= "denied"'` | Filtro línea |
| 106 | Loki | `logcli --addr=http://127.0.0.1:13100 query --since=5m --limit=20 '{env="lab",service="api"} &#124; json &#124; outcome="denied"'` | Filtro campo |
| 107 | Loki | `logcli --addr=http://127.0.0.1:13100 query --since=5m --limit=20 '{env="lab",service="api"} &#124; json &#124; __error__!=""'` | Errores parse |
| 108 | Loki | `logcli --addr=http://127.0.0.1:13100 query --since=5m 'sum(count_over_time({env="lab",service="api"}[5m]))'` | Conteo métrico |
| 109 | Loki | `logcli --addr=http://127.0.0.1:13100 labels --since=5m` | Labels sandbox aislado |
| 110 | Loki | `curl --max-time 3 -fsS http://127.0.0.1:13100/ready` | Readiness |
| 111 | Alloy | `alloy --version` | Versión |
| 112 | Alloy | `alloy validate --help` | Sintaxis |
| 113 | Alloy | `alloy validate config.alloy` | Preflight config de aula |
| 114 | Alloy | `alloy fmt config.alloy` | Formato stdout (sin flag de escritura) |
| 115 | OTel | `otelcol --version` | Versión/distribución |
| 116 | OTel | `otelcol validate --help` | Comando según distribución |
| 117 | OTel | `otelcol validate --config=collector.yml` | Preflight, no iniciar |
| 118 | Wazuh | `/var/ossec/bin/wazuh-logtest -h` | Ayuda de manager aula |
| 119 | Wazuh | `/var/ossec/bin/wazuh-logtest < fixtures/aula-events.jsonl` | Prueba de regla en manager ya configurado de aula |
| 120 | Wazuh | `/var/ossec/bin/wazuh-control status` | Estado componentes, permiso autorizado |
| 121 | Wazuh | `/var/ossec/bin/agent_control -l` | Agentes de sandbox, no publicar IDs |
| 122 | Sigma | `sigma --version` | CLI instalada previamente |
| 123 | Sigma | `sigma check --help` | Validación según plugin y versión |
| 124 | Sigma | `sigma check referencia/sigma/aula.yml` | Preflight no motor backend |
| 125 | Windows | `Get-WinEvent -ListLog Security` | Propiedades canal, no contenido |
| 126 | Windows | `Get-WinEvent -FilterHashtable @{LogName='Security';Id=4625;StartTime=(Get-Date).AddMinutes(-5)} -MaxEvents 20 &#124; Select-Object Id,TimeCreated,RecordId` | Fallos de aula minimizados (PowerShell) |
| 127 | Windows | `Get-WinEvent -FilterHashtable @{LogName='Security';Id=4624;StartTime=(Get-Date).AddMinutes(-5)} -MaxEvents 20 &#124; Select-Object Id,TimeCreated,RecordId` | Éxitos |
| 128 | Windows | `Get-WinEvent -FilterHashtable @{LogName='Security';Id=1102;StartTime=(Get-Date).AddMinutes(-5)} -MaxEvents 20 &#124; Select-Object Id,TimeCreated,RecordId` | Limpieza registro, si evento |
| 129 | Windows | `Get-WinEvent -ListLog 'Microsoft-Windows-Sysmon/Operational'` | Metadatos canal si instalado |
| 130 | Windows | `w32tm /query /status` | Estado sync |
| 131 | Windows | `w32tm /query /source` | Fuente reloj |
| 132 | Windows | `Get-Service -Name 'AulaSvc' &#124; Select-Object Name,Status` | Salud servicio de aula |
| 133 | Windows | `Get-Counter '\Processor(_Total)\% Processor Time' -MaxSamples 3` | CPU, nombres localizados según OS |
| 134 | Windows | `Get-Volume &#124; Select-Object DriveLetter,SizeRemaining,Size` | Discos aula, no publicar topología |
| 135 | Red | `suricata --build-info` | Versión/capacidades |
| 136 | Red | `suricata -T -c ./suricata-aula.yaml` | Preflight configuración de aula sólo propia |
| 137 | Red | `zeek --version` | Versión, no captura |
| 138 | Red | `zeek-cut --help` | Ayuda lectura de logs TSV propios |
