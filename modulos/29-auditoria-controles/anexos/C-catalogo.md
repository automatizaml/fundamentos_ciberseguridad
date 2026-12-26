# C. 76 consultas de referencia por plataforma

Referencias no contabilizadas como ejecutadas (algunas consultas análogas de fixtures están en H). VM/sandbox propio autorizado, datos ficticios, versiones comprobadas, sin credenciales ni activos reales. Nombres de rutas/servicios/bases son placeholders; no copiar comandos a producción. Consulta DB sólo en conexión de aula verificada; no probar acceso a sistemas/tenant sin autorización. Las de Cloud/Restic sólo repo/bucket descartable preprovisionado y rol de lectura autorizado. No escaneo, explotación, respuesta activa o cambios.

### 1. Python: Versión intérprete
~~~text
python3 --version
~~~
Interpretación: Versión intérprete. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 2. Python: Validación de datos de aula
~~~text
python3 -B -m json.tool fixtures/caso.json
~~~
Interpretación: Validación de datos de aula. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 3. Python: Denominadores explícitos
~~~text
python3 -B codigo/demo.py dashboard
~~~
Interpretación: Denominadores explícitos. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 4. Python: Límite binomial bajo supuestos
~~~text
python3 -B codigo/demo.py zero_upper
~~~
Interpretación: Límite binomial bajo supuestos. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 5. Python: Selección reproducible
~~~text
python3 -B codigo/demo.py stratified
~~~
Interpretación: Selección reproducible. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 6. Python: Integridad del catálogo
~~~text
python3 -B codigo/demo.py manifest
~~~
Interpretación: Integridad del catálogo. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 7. Linux: Comparar hash con evidencia
~~~text
sha256sum fixtures/caso.json
~~~
Interpretación: Comparar hash con evidencia. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 8. Linux: Segunda implementación
~~~text
openssl dgst -sha256 fixtures/caso.json
~~~
Interpretación: Segunda implementación. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 9. Linux: Longitud
~~~text
wc -c fixtures/caso.json
~~~
Interpretación: Longitud. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 10. Linux: Metadatos GNU
~~~text
stat -c '%s %y %a' fixtures/caso.json
~~~
Interpretación: Metadatos GNU. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 11. Linux: Tipo heurístico
~~~text
file fixtures/caso.json
~~~
Interpretación: Tipo heurístico. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 12. Linux: Ubicar criterio textual
~~~text
grep -n A29-01 fixtures/caso.json
~~~
Interpretación: Ubicar criterio textual. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 13. Linux: Cantidad de criterios
~~~text
jq '.criteria | length' fixtures/caso.json
~~~
Interpretación: Cantidad de criterios. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 14. Linux: Inventario
~~~text
jq '.assets | length' fixtures/caso.json
~~~
Interpretación: Inventario. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 15. Linux: IDs
~~~text
jq -r '.criteria[].id' fixtures/caso.json
~~~
Interpretación: IDs. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 16. Linux: Críticos
~~~text
jq '.critical' fixtures/caso.json
~~~
Interpretación: Críticos. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 17. Linux: Denominador y cobertura
~~~text
jq '.metrics' fixtures/integrador-resultado.json
~~~
Interpretación: Denominador y cobertura. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 18. Linux: Control HOLD
~~~text
jq '.gate' fixtures/integrador-resultado.json
~~~
Interpretación: Control HOLD. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 19. Linux: Unidad propia
~~~text
systemctl status lab29-demo.service --no-pager
~~~
Interpretación: Unidad propia. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 20. Linux: Identidad runtime
~~~text
systemctl show lab29-demo.service -p User -p Group
~~~
Interpretación: Identidad runtime. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 21. Linux: Configuración runtime según versión
~~~text
systemctl show lab29-demo.service -p NoNewPrivileges -p ProtectSystem
~~~
Interpretación: Configuración runtime según versión. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 22. Linux: Heurística de hardening
~~~text
systemd-analyze security lab29-demo.service
~~~
Interpretación: Heurística de hardening. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 23. Linux: Derechos de fichero propio
~~~text
stat -c '%a %U %G' ./lab29-fixture.txt
~~~
Interpretación: Derechos de fichero propio. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 24. Linux: Validar journal exportado propio
~~~text
journalctl --file=lab29-export.journal --verify
~~~
Interpretación: Validar journal exportado propio. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 25. Linux: Logs propios offline
~~~text
journalctl --file=lab29-export.journal -u lab29-demo.service --utc --no-pager
~~~
Interpretación: Logs propios offline. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 26. TLS: Versión
~~~text
openssl version
~~~
Interpretación: Versión. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 27. TLS: Metadatos cert propio
~~~text
openssl x509 -in lab29-cert.pem -noout -dates -issuer -subject
~~~
Interpretación: Metadatos cert propio. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 28. TLS: Huella del certificado de aula
~~~text
openssl x509 -in lab29-cert.pem -noout -fingerprint -sha256
~~~
Interpretación: Huella del certificado de aula. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 29. TLS: SAN de fixture
~~~text
openssl x509 -in lab29-cert.pem -noout -ext subjectAltName
~~~
Interpretación: SAN de fixture. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 30. TLS: Verificar nombre y cadena de aula, no red
~~~text
openssl verify -CAfile lab29-ca.pem -verify_hostname lab29.test lab29-cert.pem
~~~
Interpretación: Verificar nombre y cadena de aula, no red. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 31. TLS: Vigencia por ventana
~~~text
openssl x509 -in lab29-cert.pem -noout -checkend 86400
~~~
Interpretación: Vigencia por ventana. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 32. Docker: Versión
~~~text
docker --version
~~~
Interpretación: Versión. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 33. Docker: Plugin
~~~text
docker compose version
~~~
Interpretación: Plugin. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 34. Docker: Servicios declarados
~~~text
docker compose -f lab29-compose.yml config --services
~~~
Interpretación: Servicios declarados. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 35. Docker: Volúmenes declarados
~~~text
docker compose -f lab29-compose.yml config --volumes
~~~
Interpretación: Volúmenes declarados. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 36. Docker: Usuario runtime propio
~~~text
docker inspect --format '{{.Config.User}}' lab29-demo
~~~
Interpretación: Usuario runtime propio. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 37. Docker: Estado runtime
~~~text
docker inspect --format '{{.State.Status}}' lab29-demo
~~~
Interpretación: Estado runtime. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 38. Docker: ID de imagen propia
~~~text
docker image inspect --format '{{.Id}}' lab29-image
~~~
Interpretación: ID de imagen propia. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 39. Docker: Volúmenes de sandbox
~~~text
docker volume ls --filter label=course=lab29
~~~
Interpretación: Volúmenes de sandbox. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 40. PostgreSQL: Cliente
~~~text
psql --version
~~~
Interpretación: Cliente. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 41. PostgreSQL: Identidad/conexión aula
~~~text
SELECT current_database(),current_user,version();
~~~
Interpretación: Identidad/conexión aula. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 42. PostgreSQL: Flags RLS
~~~text
SELECT relname,relrowsecurity,relforcerowsecurity FROM pg_class WHERE relname='lab29_document';
~~~
Interpretación: Flags RLS. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 43. PostgreSQL: Políticas
~~~text
SELECT polname,polcmd FROM pg_policy WHERE polrelid='lab29_document'::regclass;
~~~
Interpretación: Políticas. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 44. PostgreSQL: Rol de prueba
~~~text
SELECT rolname,rolsuper,rolbypassrls FROM pg_roles WHERE rolname='lab29_reader';
~~~
Interpretación: Rol de prueba. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 45. PostgreSQL: Conteo destino propio por tenant
~~~text
SELECT tenant,count(*) FROM lab29_document GROUP BY tenant;
~~~
Interpretación: Conteo destino propio por tenant. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 46. PostgreSQL: Consulta de filas ficticias
~~~text
SELECT tenant,id,status FROM lab29_document ORDER BY tenant,id;
~~~
Interpretación: Consulta de filas ficticias. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 47. PostgreSQL: Permiso declarado, no RLS
~~~text
SELECT has_table_privilege('lab29_reader','lab29_document','SELECT');
~~~
Interpretación: Permiso declarado, no RLS. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 48. PostgreSQL: Inventario dump aula
~~~text
pg_restore --list lab29-src.dump
~~~
Interpretación: Inventario dump aula. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 49. PostgreSQL: Base backup propia compatible
~~~text
pg_verifybackup ./lab29-base
~~~
Interpretación: Base backup propia compatible. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 50. SQL Server: Instancia/DB confirmada
~~~text
SELECT DB_NAME(),SERVERPROPERTY('ProductVersion');
~~~
Interpretación: Instancia/DB confirmada. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 51. SQL Server: Modelo
~~~text
SELECT name,recovery_model_desc FROM sys.databases WHERE name=N'lab29_src';
~~~
Interpretación: Modelo. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 52. SQL Server: Header backup de aula
~~~text
RESTORE HEADERONLY FROM DISK=N'C:\Lab29\lab29-src.bak';
~~~
Interpretación: Header backup de aula. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 53. SQL Server: Logical names
~~~text
RESTORE FILELISTONLY FROM DISK=N'C:\Lab29\lab29-src.bak';
~~~
Interpretación: Logical names. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 54. SQL Server: BAK aula con checksum
~~~text
RESTORE VERIFYONLY FROM DISK=N'C:\Lab29\lab29-src.bak' WITH CHECKSUM;
~~~
Interpretación: BAK aula con checksum. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 55. SQL Server: Integridad destino aislado, prever consumo
~~~text
DBCC CHECKDB (N'lab29_restore') WITH NO_INFOMSGS;
~~~
Interpretación: Integridad destino aislado, prever consumo. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 56. SQL Server: Conteos ficticios
~~~text
SELECT tenant,COUNT_BIG(*) FROM dbo.lab29_document GROUP BY tenant;
~~~
Interpretación: Conteos ficticios. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 57. Windows: Hash propio
~~~text
Get-FileHash -Algorithm SHA256 .\lab29-fixture.txt
~~~
Interpretación: Hash propio. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 58. Windows: Metadatos propios
~~~text
Get-Item .\lab29-fixture.txt | Select-Object Length,LastWriteTimeUtc
~~~
Interpretación: Metadatos propios. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 59. Windows: Export aula
~~~text
Get-WinEvent -Path .\lab29-export.evtx -MaxEvents 5 | Select-Object Id,TimeCreated,RecordId
~~~
Interpretación: Export aula. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 60. Windows: Estado VM propia
~~~text
Get-MpComputerStatus | Select-Object AntivirusEnabled,RealTimeProtectionEnabled
~~~
Interpretación: Estado VM propia. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 61. Windows: Modo CFA
~~~text
Get-MpPreference | Select-Object EnableControlledFolderAccess
~~~
Interpretación: Modo CFA. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 62. Windows: Evento propio
~~~text
Get-WinEvent -FilterHashtable @{Path='.\lab29-export.evtx';Id=1} -MaxEvents 5
~~~
Interpretación: Evento propio. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 63. SIEM: Proyectar EVE aula
~~~text
jq -c '{timestamp,event_type,flow_id}' lab29-eve.json
~~~
Interpretación: Proyectar EVE aula. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 64. SIEM: Alertas ficticias
~~~text
jq -c 'select(.event_type=="alert") | {timestamp,flow_id}' lab29-eve.json
~~~
Interpretación: Alertas ficticias. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 65. SIEM: Minimizar Wazuh exportado
~~~text
jq -c '{timestamp,agent:.agent.id,rule:.rule.id}' lab29-wazuh.json
~~~
Interpretación: Minimizar Wazuh exportado. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 66. SIEM: Versión
~~~text
suricata --build-info
~~~
Interpretación: Versión. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 67. SIEM: Versión
~~~text
yara --version
~~~
Interpretación: Versión. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 68. SIEM: Versión
~~~text
clamscan --version
~~~
Interpretación: Versión. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 69. Backup: Versión
~~~text
restic version
~~~
Interpretación: Versión. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 70. Backup: Repositorio de aula
~~~text
restic -r ./lab29-repo snapshots
~~~
Interpretación: Repositorio de aula. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 71. Backup: Integridad estructura
~~~text
restic -r ./lab29-repo check
~~~
Interpretación: Integridad estructura. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 72. Backup: Lectura íntegra de repo, prever costo
~~~text
restic -r ./lab29-repo check --read-data
~~~
Interpretación: Lectura íntegra de repo, prever costo. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 73. Cloud: Versión cliente
~~~text
aws --version
~~~
Interpretación: Versión cliente. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 74. Cloud: Bucket propio
~~~text
aws s3api get-bucket-versioning --bucket lab29-bucket-example
~~~
Interpretación: Bucket propio. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 75. Cloud: Regla default
~~~text
aws s3api get-object-lock-configuration --bucket lab29-bucket-example
~~~
Interpretación: Regla default. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.

### 76. Cloud: Versión específica
~~~text
aws s3api get-object-retention --bucket lab29-bucket-example --key fixture.txt --version-id LAB_VERSION_ID
~~~
Interpretación: Versión específica. Confirmar ámbito, fuente, versión, error/completitud. No declarar PASS sólo por exit 0; asociar criterio y negativo.
