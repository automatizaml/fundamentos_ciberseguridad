# Anexo C — 102 referencias de consulta y preflight

[Índice](../README.md) · [Fuentes](../../../docs/referencias.md).

Este catálogo es **referencial, no ejecutado como conjunto**. Algunos comandos de fixtures coinciden con el anexo H y se verificaron allí; todas las herramientas de endpoint, motores YARA/Sigma/STIX, KQL, Wazuh y osquery permanecen NO_EJECUTADO. No se realizan consultas a servicios reales ni feeds. Antes de usar una referencia, confirmar herramienta/versión, contexto y scope, rol de lectura mínimo, VM descartable de propiedad y autorización, datos fabricados, tiempo y cantidad. PID_AULA, AULA_DEVICE_ID, AULA_ALERT_ID y rutas aula son placeholders: no reemplazar de forma general en equipos reales. Queries pueden revelar datos/estructura o consumir capacidad; proyectar sólo agregados y no exportar identificadores o PII. No usar query de KQL ficticia contra proveedor, verificar tablas y columnas. SQL requiere binding de parámetros y tabla de aula, no copiar en producción. No ejecutar acciones de respuesta, instalar agentes, cambiar reglas, capturar tráfico ni buscar credenciales. No escanear archivos ajenos ni recorrer directorios. No ejecutar sin preflight y revisión de alcance. Para resultados realmente observados, A/B/H.

| N.º | Plataforma | Comando / expresión | Sentido |
|---:|---|---|---|
| 1 | Linux | `journalctl --version` | Cliente journal |
| 2 | Linux | `journalctl --help` | Flags por versión |
| 3 | Linux | `journalctl -u aula-agent.service -n 10 --no-pager` | Sólo unidad ficticia autorizada, datos mínimos |
| 4 | Linux | `journalctl -u aula-agent.service --since '2026-12-25 10:00:00 UTC' --until '2026-12-25 10:05:00 UTC' -o json --no-pager` | Rango de aula |
| 5 | Linux | `systemctl show aula-agent.service -p ActiveState -p SubState -p NRestarts` | Estado, no salud completa |
| 6 | Linux | `systemctl show aula-agent.service -p ExecMainStatus` | Resultado servicio propio |
| 7 | Linux | `systemctl show aula-agent.service -p MemoryCurrent -p CPUUsageNSec` | Consumo según soporte |
| 8 | Linux | `timedatectl show -p NTPSynchronized -p Timezone` | Reloj/zona, no offset real |
| 9 | Linux | `chronyc tracking` | Offset, precisión |
| 10 | Linux | `stat ./fixtures/documento-aula.txt` | Metadata archivo fixture |
| 11 | Linux | `sha256sum -c ./manifest-aula.sha256` | Verificación lista sólo ficheros aula (generar y revisar manifest antes) |
| 12 | Linux | `file ./fixtures/documento-aula.txt` | Tipo aproximado |
| 13 | Linux | `wc -c ./fixtures/documento-aula.txt` | Tamaño |
| 14 | Linux | `grep -nF AULA25_CONTROL_POSITIVO fixtures/texto-regla.txt` | Patrón benigno |
| 15 | Linux | `ps -p PID_AULA -o pid,ppid,etime,stat` | Solo proceso de aula, sin argumentos |
| 16 | Linux | `df -h ./aula-data` | Espacio volumen aula |
| 17 | Linux | `df -i ./aula-data` | Inodes |
| 18 | Windows | `Get-WinEvent -ListLog 'Microsoft-Windows-Sysmon/Operational'` | Metadatos canal propio, requiere Sysmon |
| 19 | Windows | `Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-Sysmon/Operational';Id=1;StartTime=(Get-Date).AddMinutes(-5)} -MaxEvents 10 &#124; Select-Object Id,TimeCreated,RecordId` | Proceso, sólo metadatos en VM de aula |
| 20 | Windows | `Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-Sysmon/Operational';Id=3;StartTime=(Get-Date).AddMinutes(-5)} -MaxEvents 10 &#124; Select-Object Id,TimeCreated,RecordId` | Red, si configurado; no destinos |
| 21 | Windows | `Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-Sysmon/Operational';Id=11;StartTime=(Get-Date).AddMinutes(-5)} -MaxEvents 10 &#124; Select-Object Id,TimeCreated,RecordId` | Archivo, metadatos |
| 22 | Windows | `Get-WinEvent -ListLog Security` | Canal y retención |
| 23 | Windows | `Get-WinEvent -FilterHashtable @{LogName='Security';Id=4625;StartTime=(Get-Date).AddMinutes(-5)} -MaxEvents 10 &#124; Select-Object Id,TimeCreated,RecordId` | Fallos login restringidos |
| 24 | Windows | `Get-WinEvent -FilterHashtable @{LogName='Security';Id=4624;StartTime=(Get-Date).AddMinutes(-5)} -MaxEvents 10 &#124; Select-Object Id,TimeCreated,RecordId` | Éxitos |
| 25 | Windows | `Get-WinEvent -FilterHashtable @{LogName='Security';Id=1102;StartTime=(Get-Date).AddMinutes(-5)} -MaxEvents 10 &#124; Select-Object Id,TimeCreated,RecordId` | Borrado si observado; contexto |
| 26 | Windows | `Get-Service -Name 'AulaAgent' &#124; Select-Object Name,Status` | Estado servicio aula |
| 27 | Windows | `Get-Process -Id PID_AULA &#124; Select-Object Id,ProcessName,StartTime` | Solo PID aula, no args |
| 28 | Windows | `Get-FileHash -Algorithm SHA256 .\fixtures\documento-aula.txt` | Hash archivo de aula |
| 29 | Windows | `Get-AuthenticodeSignature .\aula-binary.bin &#124; Select-Object Status,StatusMessage` | Sólo binario propio aprobado, no ejecutarlo |
| 30 | Windows | `w32tm /query /status` | Reloj equipo aula |
| 31 | Windows | `Get-Volume &#124; Select-Object DriveLetter,SizeRemaining,Size` | Capacidad VM propia |
| 32 | Windows | `Get-MpComputerStatus &#124; Select-Object AMServiceEnabled,AntivirusEnabled,RealTimeProtectionEnabled` | Estado Defender si presente, no modificar |
| 33 | Windows | `Get-MpComputerStatus &#124; Select-Object AntivirusSignatureLastUpdated` | Fecha definiciones |
| 34 | Sysmon | `Sysmon64.exe -?` | Ayuda local de binario previamente disponible, no instalar/configurar |
| 35 | osquery | `osqueryi --version` | Versión |
| 36 | osquery | `osqueryi --help` | Flags |
| 37 | osquery | `osqueryi --json 'SELECT version FROM osquery_info;'` | Versión tabla, VM aula |
| 38 | osquery | `osqueryi --json 'SELECT count(*) AS n FROM osquery_info;'` | Cardinalidad fuente interna |
| 39 | osquery | `osqueryi --json 'SELECT name,version FROM os_version;'` | OS VM propia |
| 40 | osquery | `osqueryi --json 'SELECT version FROM kernel_info;'` | Linux kernel de VM; verificar tabla soportada |
| 41 | osquery | `osqueryi --json 'SELECT pid,parent FROM processes WHERE pid=PID_AULA;'` | Proceso explícito de aula |
| 42 | osquery | `osqueryi --json 'SELECT count(*) AS n FROM processes WHERE pid=PID_AULA;'` | Presencia de proceso fixture |
| 43 | osquery | `osqueryi --json 'SELECT sha256 FROM hash WHERE path="/aula/fixtures/documento-aula.txt";'` | Hash archivo explícito propio |
| 44 | osquery | `osqueryi --json 'SELECT path,size FROM file WHERE path="/aula/fixtures/documento-aula.txt";'` | Metadata archivo explícito |
| 45 | osquery | `osqueryi --json 'SELECT count(*) AS n FROM osquery_schedule;'` | Cantidad schedule |
| 46 | osquery | `osqueryi --json 'SELECT name,executions FROM osquery_schedule;'` | Ejecuciones, sólo VM de aula |
| 47 | Wazuh | `/var/ossec/bin/wazuh-control status` | Estado componentes en manager de aula |
| 48 | Wazuh | `/var/ossec/bin/wazuh-logtest -h` | Ayuda del motor |
| 49 | Wazuh | `/var/ossec/bin/wazuh-logtest < fixtures/autorizacion.jsonl` | Fixture, sólo manager descartable ya configurado |
| 50 | Wazuh | `/var/ossec/bin/agent_control -l` | Inventario de sandbox propio, no publicar identificadores |
| 51 | YARA | `yara --version` | Versión motor |
| 52 | YARA | `yara --help` | Opciones |
| 53 | YARA | `yara referencia/reglas/aula.yar fixtures/texto-regla.txt` | Positivo benigno, fixture fijo |
| 54 | YARA | `yara referencia/reglas/aula.yar fixtures/texto-negativo.txt` | Negativo benigno |
| 55 | YARA | `yara -c referencia/reglas/aula.yar fixtures/texto-regla.txt` | Conteo coincidencias |
| 56 | YARA | `yara -c referencia/reglas/aula.yar fixtures/texto-negativo.txt` | Conteo cero esperado |
| 57 | Sigma | `sigma --version` | CLI |
| 58 | Sigma | `sigma --help` | Flags |
| 59 | Sigma | `sigma check --help` | Preflight según plugin |
| 60 | Sigma | `sigma check referencia/reglas/autorizacion.yml` | Validación versión, no backend |
| 61 | Sigma | `sigma convert --help` | Opciones de conversión, no envío |
| 62 | CTI | `python3 -m pip show stix2` | Inspección sólo paquete local; no instalar |
| 63 | CTI | `python3 -m pip show taxii2-client` | Inspección sólo paquete local; no instalar |
| 64 | CTI | `stix2_validator --help` | Herramienta si instalada, nombre según distribución |
| 65 | CTI | `stix2_validator fixtures/indicator-aula.json` | Validación externa de estándar, no se ejecutó |
| 66 | CTI | `python3 -m json.tool fixtures/indicator-aula.json` | JSON, validación sintáctica no STIX |
| 67 | CTI | `jq -e '.spec_version=="2.1"' fixtures/indicator-aula.json` | Versión declarada |
| 68 | CTI | `jq -r '.id,.modified' fixtures/indicator-aula.json` | Identidad versión ficticia |
| 69 | CTI | `jq -e '.type=="indicator" and .pattern_type=="stix"' fixtures/indicator-aula.json` | Campos perfil |
| 70 | CTI | `jq -r '.valid_until' fixtures/indicator-aula.json` | Expiración del indicador ficticio |
| 71 | CTI | `jq -r '.start.more,.start.next,.p2.more' fixtures/taxii-paginas.json` | Paginación simulada |
| 72 | CTI | `jq '.start.objects&#124;length' fixtures/taxii-paginas.json` | Tamaño primera página |
| 73 | CTI | `jq -e '.max_pages==10' referencia/cti/politica.json` | Límite declarado |
| 74 | CTI | `jq -e '.on_revoked=="exclude_from_active"' referencia/cti/politica.json` | Política |
| 75 | CTI | `jq -e '.mode=="OFFLINE_FIXTURES_ONLY"' referencia/cti/politica.json` | Sin feed real |
| 76 | SIEM SQL | `SELECT action,outcome,count(*) FROM events WHERE tenant=? AND t>=? AND t<? GROUP BY action,outcome;` | SQL parametrizado de aula, vincular parámetros en driver |
| 77 | SIEM SQL | `SELECT count(DISTINCT id) FROM alerts WHERE tenant=?;` | Episodios por ID, tabla hipotética |
| 78 | SIEM SQL | `SELECT source,count(*) FROM events WHERE tenant=? GROUP BY source;` | Distribución fuente |
| 79 | SIEM SQL | `SELECT outcome,count(*) FROM events WHERE tenant=? AND t>=? AND t<? GROUP BY outcome;` | Conteo ventana |
| 80 | SIEM SQL | `SELECT id,max(version) FROM proposals GROUP BY id;` | Versión máxima, ledger hipotético |
| 81 | SIEM SQL | `SELECT id,version,state FROM proposals WHERE id=?;` | Consulta estado |
| 82 | KQL aula | `AulaEvents &#124; where TenantRef == "tenant-a" &#124; summarize count() by Outcome` | Tabla imaginaria, scope |
| 83 | KQL aula | `AulaEvents &#124; where TenantRef == "tenant-a" &#124; summarize count() by bin(EventTime,1m)` | Agregado temporal |
| 84 | KQL aula | `AulaEvents &#124; where TenantRef == "tenant-a" &#124; where Outcome == "denied" &#124; count` | Denegaciones |
| 85 | KQL aula | `AulaEvents &#124; where TenantRef == "tenant-a" &#124; project EventTime,Action,Outcome &#124; take 20` | Proyección acotada |
| 86 | KQL aula | `AulaEvents &#124; where TenantRef == "tenant-a" &#124; summarize dcount(EventId) by Action` | Aproximación cardinalidad |
| 87 | KQL aula | `AulaEvents &#124; where TenantRef == "tenant-a" &#124; summarize min(EventTime),max(EventTime) by Source` | Cobertura temporal |
| 88 | KQL Defender | `DeviceProcessEvents &#124; where Timestamp between (datetime(2026-12-25T10:00:00Z) .. datetime(2026-12-25T10:05:00Z)) &#124; where DeviceId == "AULA_DEVICE_ID" &#124; summarize count() by ActionType` | Sólo dispositivo de aula explícito |
| 89 | KQL Defender | `DeviceNetworkEvents &#124; where Timestamp between (datetime(2026-12-25T10:00:00Z) .. datetime(2026-12-25T10:05:00Z)) &#124; where DeviceId == "AULA_DEVICE_ID" &#124; summarize count() by ActionType` | Agregado, no destinos |
| 90 | KQL Defender | `AlertInfo &#124; where Timestamp between (datetime(2026-12-25T10:00:00Z) .. datetime(2026-12-25T10:05:00Z)) &#124; where AlertId == "AULA_ALERT_ID" &#124; project Timestamp,Severity,Category` | Metadatos de alerta autorizada |
| 91 | KQL Defender | `AlertEvidence &#124; where Timestamp between (datetime(2026-12-25T10:00:00Z) .. datetime(2026-12-25T10:05:00Z)) &#124; where AlertId == "AULA_ALERT_ID" &#124; summarize count() by EntityType` | Tipos evidencia sin PII |
| 92 | SOAR | `jq -e '.mode=="DRY_RUN_ONLY"' referencia/soar/propuesta.json` | Modo simulado |
| 93 | SOAR | `jq -e '.approved_by!=.requested_by' referencia/soar/propuesta.json` | Separación de strings, no identidad real |
| 94 | SOAR | `jq -e '.status=="PROPOSED"' referencia/soar/propuesta.json` | No acción |
| 95 | SOAR | `jq -r '.expires_utc,.owner' referencia/soar/propuesta.json` | Expiración y dueño ficticios |
| 96 | SOAR | `jq -e 'has("rollback_plan") and has("evidence_ref")' referencia/soar/propuesta.json` | Campos requeridos |
| 97 | Offline | `python3 -m json.tool fixtures/procesos.json` | Sintaxis JSON |
| 98 | Offline | `jq -r '.[]&#124;[.host,.boot,.id,.parent]&#124;@tsv' fixtures/procesos.json` | Grafo local |
| 99 | Offline | `jq '[.[]&#124;select(.parent==null)]&#124;length' fixtures/procesos.json` | Cantidad raíces |
| 100 | Offline | `jq -s 'map(.tenant)&#124;unique' fixtures/autorizacion.jsonl` | Tenant fixture |
| 101 | Offline | `jq -s 'group_by(.kind)&#124;map({kind:.[0].kind,count:length})' fixtures/autorizacion.jsonl` | Tipo evento |
| 102 | Offline | `jq -s 'map(select(.result=="unexpected_allow"))&#124;length' fixtures/autorizacion.jsonl` | Casos de revisión |
