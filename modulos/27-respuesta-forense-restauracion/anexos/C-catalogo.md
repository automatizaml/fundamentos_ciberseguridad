# C. Catálogo de plataforma: referencia no ejecutada

100 consultas de referencia para **sandbox propio autorizado y datos ficticios**. No ejecutar en host productivo, no apuntar a archivos o dispositivos ajenos. Todos los nombres de archivo, DB, tabla y volumen son placeholders de aula; aprovisionar aparte y verificar identidad/destino. No copiar paths reales. Algunas consultas consumen recursos; confirmar versión, permisos, escala y disponibilidad. Linux GNU/BSD, PowerShell y formatos dependientes de plataforma. PostgreSQL y SQL Server sólo en la conexión de aula confirmada; consultar guías L/M para procedimiento de cambios. No hay ejecución de journald, EVTX, jq, motores PG/SQLServer, Docker, Wazuh, ni macOS aquí; aun si una utilidad existe, estas referencias no se ejecutaron.

### 01. Linux — Hash de copia de aula
~~~text
sha256sum -- source.bin
~~~
**Interpretación:** Hash de copia de aula. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 02. Linux — Verificar manifiesto confiable, paths propios revisados
~~~text
sha256sum -c manifest.sha256
~~~
**Interpretación:** Verificar manifiesto confiable, paths propios revisados. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 03. Linux — Segunda implementación SHA-256
~~~text
openssl dgst -sha256 source.bin
~~~
**Interpretación:** Segunda implementación SHA-256. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 04. Linux — Tiempos, modo, tamaño sin atribuir autor
~~~text
stat source.bin
~~~
**Interpretación:** Tiempos, modo, tamaño sin atribuir autor. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 05. Linux — Tamaño, mtime y ctime GNU
~~~text
stat -c '%s %y %z' source.bin
~~~
**Interpretación:** Tamaño, mtime y ctime GNU. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 06. Linux — Clasificación heurística de formato
~~~text
file source.bin
~~~
**Interpretación:** Clasificación heurística de formato. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 07. Linux — Cantidad bytes
~~~text
wc -c source.bin
~~~
**Interpretación:** Cantidad bytes. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 08. Linux — Igualdad binaria y exit code
~~~text
cmp -s source.bin copy.bin
~~~
**Interpretación:** Igualdad binaria y exit code. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 09. Linux — Cabecera de la copia propia
~~~text
od -An -tx1 -N 64 source.bin
~~~
**Interpretación:** Cabecera de la copia propia. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 10. Linux — Visualización limitada
~~~text
xxd -l 64 source.bin
~~~
**Interpretación:** Visualización limitada. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 11. Linux — Existencia y tamaño, no contenido
~~~text
ls -l -- source.bin copy.bin
~~~
**Interpretación:** Existencia y tamaño, no contenido. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 12. Linux — Sólo symlink de laboratorio
~~~text
readlink -- alias.bin
~~~
**Interpretación:** Sólo symlink de laboratorio. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 13. Linux — Inventario de ruta propia
~~~text
find ./lab27-fixtures -maxdepth 1 -type f -print
~~~
**Interpretación:** Inventario de ruta propia. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 14. Linux — Tamaño agregado de aula
~~~text
du -sh ./lab27-fixtures
~~~
**Interpretación:** Tamaño agregado de aula. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 15. Linux — Listar archive propio, no extraer
~~~text
tar -tf own-fixture.tar
~~~
**Interpretación:** Listar archive propio, no extraer. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 16. Linux — Inspección metadatos de miembros
~~~text
tar -tvf own-fixture.tar
~~~
**Interpretación:** Inspección metadatos de miembros. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 17. Linux — Verificar stream comprimido propio
~~~text
gzip -t own-fixture.gz
~~~
**Interpretación:** Verificar stream comprimido propio. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 18. Linux — Listar contenido sin extraer
~~~text
unzip -l own-fixture.zip
~~~
**Interpretación:** Listar contenido sin extraer. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 19. Linux — Convertir a UTC con GNU date
~~~text
date -u -d '2026-12-26T09:00:00-03:00'
~~~
**Interpretación:** Convertir a UTC con GNU date. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 20. Linux — Convertir epoch de aula, no reloj remoto
~~~text
date -u -d '@1798286400'
~~~
**Interpretación:** Convertir epoch de aula, no reloj remoto. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 21. Linux — Identificar IDs únicos, no ordenar eventos por texto a ciegas
~~~text
sort -u fixture-ids.txt
~~~
**Interpretación:** Identificar IDs únicos, no ordenar eventos por texto a ciegas. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 22. Linux — Conteo de IDs (pipeline en shell)
~~~text
sort fixture-ids.txt | uniq -c
~~~
**Interpretación:** Conteo de IDs (pipeline en shell). Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 23. Linux — Número de líneas; no implica JSON válido
~~~text
wc -l events.jsonl
~~~
**Interpretación:** Número de líneas; no implica JSON válido. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 24. Linux — Previsualización de datos sintéticos
~~~text
head -n 3 events.jsonl
~~~
**Interpretación:** Previsualización de datos sintéticos. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 25. Linux — Últimas líneas recibidas, no orden causal
~~~text
tail -n 3 events.jsonl
~~~
**Interpretación:** Últimas líneas recibidas, no orden causal. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 26. Linux — Filtro texto, no clasificación definitiva
~~~text
grep -n 'denied' events.jsonl
~~~
**Interpretación:** Filtro texto, no clasificación definitiva. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 27. Linux — Proyectar ID de aula (jq)
~~~text
jq -c '.event_id' fixture-events.jsonl
~~~
**Interpretación:** Proyectar ID de aula (jq). Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 28. Linux — Conteo denegado sobre JSONL válido propio
~~~text
jq -s '[.[] | select(.outcome=="denied")] | length' fixture-events.jsonl
~~~
**Interpretación:** Conteo denegado sobre JSONL válido propio. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 29. Linux — Conteo por tenant; revisar origen y binding
~~~text
jq -s 'group_by(.tenant) | map({tenant:.[0].tenant,n:length})' fixture-events.jsonl
~~~
**Interpretación:** Conteo por tenant; revisar origen y binding. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 30. Linux — Validar tipo documento JSON
~~~text
jq -e 'type=="object"' config.json
~~~
**Interpretación:** Validar tipo documento JSON. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 31. Journal — Comprobar journal exportado propio, no host
~~~text
journalctl --file=demo.journal --verify
~~~
**Interpretación:** Comprobar journal exportado propio, no host. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 32. Journal — Identidad y metadatos archivo
~~~text
journalctl --file=demo.journal --header
~~~
**Interpretación:** Identidad y metadatos archivo. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 33. Journal — Boot IDs del fichero exportado
~~~text
journalctl --file=demo.journal --list-boots
~~~
**Interpretación:** Boot IDs del fichero exportado. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 34. Journal — Timestamps UTC explícitos
~~~text
journalctl --file=demo.journal -o short-iso-precise --utc
~~~
**Interpretación:** Timestamps UTC explícitos. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 35. Journal — Salida estructurada sólo fixture
~~~text
journalctl --file=demo.journal -o json --no-pager
~~~
**Interpretación:** Salida estructurada sólo fixture. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 36. Journal — Filtro unidad de aula
~~~text
journalctl --file=demo.journal -u demo.service --utc --no-pager
~~~
**Interpretación:** Filtro unidad de aula. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 37. Journal — Nivel de mensaje, no impacto negocio
~~~text
journalctl --file=demo.journal -p warning --no-pager
~~~
**Interpretación:** Nivel de mensaje, no impacto negocio. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 38. Journal — Ventana ficticia
~~~text
journalctl --file=demo.journal --since '2026-12-26 12:00:00 UTC' --until '2026-12-26 12:05:00 UTC' --utc
~~~
**Interpretación:** Ventana ficticia. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 39. Windows — Hash artefacto propio
~~~text
Get-FileHash -Algorithm SHA256 .\source.bin
~~~
**Interpretación:** Hash artefacto propio. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 40. Windows — Metadatos de archivo de aula
~~~text
Get-Item .\source.bin | Select-Object Length,LastWriteTimeUtc,CreationTimeUtc
~~~
**Interpretación:** Metadatos de archivo de aula. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 41. Windows — Muestra de propio JSONL
~~~text
Get-Content .\fixture.jsonl -TotalCount 3
~~~
**Interpretación:** Muestra de propio JSONL. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 42. Windows — Últimas líneas
~~~text
Get-Content .\fixture.jsonl -Tail 3
~~~
**Interpretación:** Últimas líneas. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 43. Windows — Lectura offline propia
~~~text
Get-WinEvent -Path .\lab27.evtx -MaxEvents 10
~~~
**Interpretación:** Lectura offline propia. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 44. Windows — Primeros eventos registrados
~~~text
Get-WinEvent -Path .\lab27.evtx -Oldest -MaxEvents 5
~~~
**Interpretación:** Primeros eventos registrados. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 45. Windows — Proyección minimizada
~~~text
Get-WinEvent -Path .\lab27.evtx -MaxEvents 5 | Select-Object Id,TimeCreated,RecordId
~~~
**Interpretación:** Proyección minimizada. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 46. Windows — XML de evento de aula, no logs reales
~~~text
Get-WinEvent -Path .\lab27.evtx -MaxEvents 1 | ForEach-Object {$_.ToXml()}
~~~
**Interpretación:** XML de evento de aula, no logs reales. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 47. Windows — Filtrado de ID de fixture nativo conocido
~~~text
Get-WinEvent -FilterHashtable @{Path='.\lab27.evtx';Id=1000} -MaxEvents 5
~~~
**Interpretación:** Filtrado de ID de fixture nativo conocido. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 48. Windows — Normalización UTC
~~~text
[DateTimeOffset]::Parse('2026-12-26T09:00:00-03:00').UtcDateTime
~~~
**Interpretación:** Normalización UTC. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 49. Windows — Conciliar listas propias
~~~text
Compare-Object (Get-Content .\expected-ids.txt) (Get-Content .\actual-ids.txt)
~~~
**Interpretación:** Conciliar listas propias. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 50. Windows — Inventario limitado
~~~text
Get-ChildItem .\lab27-fixtures -File | Select-Object Name,Length
~~~
**Interpretación:** Inventario limitado. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 51. Windows — Lectura de EVTX propio
~~~text
wevtutil qe .\lab27.evtx /lf:true /c:5 /f:xml
~~~
**Interpretación:** Lectura de EVTX propio. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 52. macOS — Huella de copia propia
~~~text
shasum -a 256 source.bin
~~~
**Interpretación:** Huella de copia propia. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 53. macOS — Metadatos BSD
~~~text
stat -f '%z %Sm %Sc' source.bin
~~~
**Interpretación:** Metadatos BSD. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 54. macOS — Conversión de fecha de aula
~~~text
date -j -u -f '%Y-%m-%dT%H:%M:%SZ' '2026-12-26T12:00:00Z' '+%s'
~~~
**Interpretación:** Conversión de fecha de aula. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 55. macOS — Comparar bytes
~~~text
cmp -s source.bin copy.bin
~~~
**Interpretación:** Comparar bytes. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 56. macOS — Validar plist de aula
~~~text
plutil -lint own-fixture.plist
~~~
**Interpretación:** Validar plist de aula. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 57. PostgreSQL — Versión cliente
~~~text
psql --version
~~~
**Interpretación:** Versión cliente. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 58. PostgreSQL — Versión dump
~~~text
pg_dump --version
~~~
**Interpretación:** Versión dump. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 59. PostgreSQL — Versión restore
~~~text
pg_restore --version
~~~
**Interpretación:** Versión restore. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 60. PostgreSQL — Versión verificadora de físico
~~~text
pg_verifybackup --version
~~~
**Interpretación:** Versión verificadora de físico. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 61. PostgreSQL — Inventario archive propio
~~~text
pg_restore --list lab27-src.dump
~~~
**Interpretación:** Inventario archive propio. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 62. PostgreSQL — Validar base backup propia compatible, no arranque
~~~text
pg_verifybackup ./lab27-base
~~~
**Interpretación:** Validar base backup propia compatible, no arranque. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 63. PostgreSQL — Identidad y versión en conexión sólo sandbox
~~~text
SELECT current_database(),current_user,version();
~~~
**Interpretación:** Identidad y versión en conexión sólo sandbox. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 64. PostgreSQL — Versión servidor
~~~text
SHOW server_version;
~~~
**Interpretación:** Versión servidor. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 65. PostgreSQL — Nivel WAL
~~~text
SHOW wal_level;
~~~
**Interpretación:** Nivel WAL. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 66. PostgreSQL — Estado archive en aula
~~~text
SHOW archive_mode;
~~~
**Interpretación:** Estado archive en aula. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 67. PostgreSQL — Estado restore en destino de aula
~~~text
SELECT pg_is_in_recovery();
~~~
**Interpretación:** Estado restore en destino de aula. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 68. PostgreSQL — Conteos por tenant
~~~text
SELECT tenant,count(*) FROM lab27_document GROUP BY tenant ORDER BY tenant;
~~~
**Interpretación:** Conteos por tenant. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 69. PostgreSQL — Reconciliar filas
~~~text
SELECT tenant,doc_id,status FROM lab27_document ORDER BY tenant,doc_id;
~~~
**Interpretación:** Reconciliar filas. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 70. PostgreSQL — Visible RLS de tabla de aula; no prueba lógica
~~~text
SELECT schemaname,tablename,rowsecurity FROM pg_tables WHERE tablename='lab27_document';
~~~
**Interpretación:** Visible RLS de tabla de aula; no prueba lógica. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 71. PostgreSQL — Flags de RLS, revisar rol
~~~text
SELECT relname,relrowsecurity,relforcerowsecurity FROM pg_class WHERE relname='lab27_document';
~~~
**Interpretación:** Flags de RLS, revisar rol. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 72. PostgreSQL — Inventario política
~~~text
SELECT polname,polcmd FROM pg_policy WHERE polrelid='lab27_document'::regclass;
~~~
**Interpretación:** Inventario política. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 73. SQL Server — Confirmar DB y versión
~~~text
SELECT DB_NAME(),SERVERPROPERTY('ProductVersion');
~~~
**Interpretación:** Confirmar DB y versión. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 74. SQL Server — Modelo de recuperación fuente ficticia
~~~text
SELECT name,recovery_model_desc,state_desc FROM sys.databases WHERE name=N'lab27_src';
~~~
**Interpretación:** Modelo de recuperación fuente ficticia. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 75. SQL Server — Tipo, posición y LSN de backup propio
~~~text
RESTORE HEADERONLY FROM DISK=N'C:\Lab27\nuevo\lab27_src.bak';
~~~
**Interpretación:** Tipo, posición y LSN de backup propio. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 76. SQL Server — Nombres lógicos para MOVE de destino nuevo
~~~text
RESTORE FILELISTONLY FROM DISK=N'C:\Lab27\nuevo\lab27_src.bak';
~~~
**Interpretación:** Nombres lógicos para MOVE de destino nuevo. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 77. SQL Server — Verificar backup de aula con CHECKSUM
~~~text
RESTORE VERIFYONLY FROM DISK=N'C:\Lab27\nuevo\lab27_src.bak' WITH CHECKSUM;
~~~
**Interpretación:** Verificar backup de aula con CHECKSUM. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 78. SQL Server — Confirmar destino
~~~text
SELECT DB_NAME() AS sandbox_name;
~~~
**Interpretación:** Confirmar destino. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 79. SQL Server — Integridad del destino de aula, prever recursos
~~~text
DBCC CHECKDB (N'lab27_restore') WITH NO_INFOMSGS;
~~~
**Interpretación:** Integridad del destino de aula, prever recursos. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 80. SQL Server — Reconciliar por empresa ficticia
~~~text
SELECT tenant,COUNT_BIG(*) n,SUM(units) total FROM dbo.lab27_document GROUP BY tenant;
~~~
**Interpretación:** Reconciliar por empresa ficticia. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 81. SQL Server — Verificar filas en destino
~~~text
SELECT tenant,doc_id,status,units FROM dbo.lab27_document ORDER BY tenant,doc_id;
~~~
**Interpretación:** Verificar filas en destino. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 82. SQL Server — Validar roles/login de aula
~~~text
SELECT name,type_desc FROM sys.database_principals WHERE type IN ('S','U','R');
~~~
**Interpretación:** Validar roles/login de aula. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 83. SQLite CLI — Versión ejecutable (no Python)
~~~text
sqlite3 --version
~~~
**Interpretación:** Versión ejecutable (no Python). Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 84. SQLite CLI — Sólo archivo de aula confirmado existente
~~~text
sqlite3 -readonly lab27_restore.sqlite 'PRAGMA integrity_check;'
~~~
**Interpretación:** Sólo archivo de aula confirmado existente. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 85. SQLite CLI — Chequeo rápido, no sustituto completo
~~~text
sqlite3 -readonly lab27_restore.sqlite 'PRAGMA quick_check;'
~~~
**Interpretación:** Chequeo rápido, no sustituto completo. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 86. SQLite CLI — Restricciones de aula
~~~text
sqlite3 -readonly lab27_restore.sqlite 'PRAGMA foreign_key_check;'
~~~
**Interpretación:** Restricciones de aula. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 87. SQLite CLI — Conteo snapshot
~~~text
sqlite3 -readonly lab27_restore.sqlite 'SELECT COUNT(*) FROM ledger;'
~~~
**Interpretación:** Conteo snapshot. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 88. SQLite CLI — Filas esperadas
~~~text
sqlite3 -readonly lab27_restore.sqlite 'SELECT id,value FROM ledger ORDER BY id;'
~~~
**Interpretación:** Filas esperadas. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 89. Docker — Cliente y plugin versión
~~~text
docker compose version
~~~
**Interpretación:** Cliente y plugin versión. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 90. Docker — Versión cliente
~~~text
docker --version
~~~
**Interpretación:** Versión cliente. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 91. Docker — Volúmenes propios etiquetados; sólo daemon descartable
~~~text
docker volume ls --filter label=course=lab27
~~~
**Interpretación:** Volúmenes propios etiquetados; sólo daemon descartable. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 92. Docker — Nombre y driver propio sin secretos
~~~text
docker volume inspect --format '{{.Name}} {{.Driver}}' lab27_volume
~~~
**Interpretación:** Nombre y driver propio sin secretos. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 93. Docker — Servicios de configuración de aula sin imprimir env
~~~text
docker compose -f lab27-compose.yml config --services
~~~
**Interpretación:** Servicios de configuración de aula sin imprimir env. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 94. Docker — Volúmenes declarados en aula
~~~text
docker compose -f lab27-compose.yml config --volumes
~~~
**Interpretación:** Volúmenes declarados en aula. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 95. Docker — Estado de contenedor propio aislado
~~~text
docker inspect --format '{{.State.Status}}' lab27_service
~~~
**Interpretación:** Estado de contenedor propio aislado. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 96. SIEM — Proyección de fuente sintética
~~~text
jq -c '{tenant,event_id,outcome}' fixture-events.jsonl
~~~
**Interpretación:** Proyección de fuente sintética. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 97. SIEM — Conteo JSON válido
~~~text
jq -s 'length' fixture-events.jsonl
~~~
**Interpretación:** Conteo JSON válido. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 98. SIEM — IDs únicos sin scope; comparar con binding
~~~text
jq -s 'map(.event_id) | unique | length' fixture-events.jsonl
~~~
**Interpretación:** IDs únicos sin scope; comparar con binding. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 99. SIEM — Agrupación de aula sin resolver conflicto
~~~text
jq -s 'group_by([.tenant,.event_id]) | map({key:.[0].event_id,n:length})' fixture-events.jsonl
~~~
**Interpretación:** Agrupación de aula sin resolver conflicto. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.

### 100. SIEM — Detectar/marcar presencia de ID; no valida contrato
~~~text
jq -c 'select(.event_id!=null)' fixture-events.jsonl
~~~
**Interpretación:** Detectar/marcar presencia de ID; no valida contrato. Si fuente, ámbito o versión no están comprobados, detener y registrar NO_EJECUTADO.
