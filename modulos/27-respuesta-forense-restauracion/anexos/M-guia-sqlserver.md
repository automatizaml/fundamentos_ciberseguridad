# M. SQL Server: backup, restauración y comprobación de Softland

**Referencia de staging, no ejecutada.** SQL Server 2012 en instalaciones antiguas y versiones soportadas modernas tienen diferencias; confirmar release, edición, service pack, cifrado, permisos, compatibilidad y soporte con DBA/proveedor. No modificar servidor real ni base Softland. Todos los nombres siguientes son exclusivos de un laboratorio nuevo, ficticio, aislado y autorizado. Referencias [Microsoft backup/restore](https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/back-up-and-restore-of-sql-server-databases), [RESTORE](https://learn.microsoft.com/en-us/sql/t-sql/statements/restore-statements-transact-sql), [DBCC CHECKDB](https://learn.microsoft.com/en-us/sql/t-sql/database-console-commands/dbcc-checkdb-transact-sql).

## 1. Modelo y fuente
Un MDF es un archivo del motor, no un backup consistente; las páginas se modifican mientras el log permite recuperarlas. Un LDF no equivale a una cadena de backups de log. Detach, offline, copia manual o reinicio modifican disponibilidad y evidencia. No son un procedimiento de adquisición o backup rutinario. Una copia de un archivo activo puede ser inconsistente. Priorizar backup nativo controlado; una adquisición forense requiere plan separado.

En el sandbox confirmar instancia y base en SSMS con una cuenta acotada:
~~~sql
SELECT DB_NAME() AS db, SERVERPROPERTY('ProductVersion') AS version,
       SERVERPROPERTY('Edition') AS edition;
SELECT name, recovery_model_desc, state_desc
FROM sys.databases WHERE name = N'lab27_src';
~~~
Confirmar con administrador que las rutas son del **servidor**, no del cliente SSMS. Crear base sintética separada y tabla simple: tenant, doc_id, status, units. Introducir filas a/d1/signed/10, a/d2/pending/20, b/d1/pending/7. Mantener resultado esperado por tenant (a: 2,30; b:1,7). No utilizar datos de nómina reales.

## 2. Full, diferencial y log
- Full: base para restore; contiene información suficiente para recuperación al punto del backup, no permite por sí mismo restaurar cada instante posterior.
- Differential: cambios desde base diferencial LSN. Seleccionar full que corresponda; un COPY_ONLY full no modifica la base diferencial normal.
- Log: bajo modelo FULL o BULK_LOGGED cuando procede; continuidad de LSN, recovery fork, medios y compatibilidad. El modelo SIMPLE no permite la misma estrategia de point-in-time. Cambiar recovery model sin plan puede afectar recuperación; no hacerlo aquí.
- Tail-log: decisión del DBA según salud de base y pérdida tolerable; no ejecutar en el ejercicio, puede alterar disponibilidad.
- PITR: restaurar full compatible, diferencial si corresponde y logs continuos hasta target; NORECOVERY mantiene destino en restoring hasta último paso; RECOVERY finaliza la cadena para abrirlo. STOPAT depende de backup y modelo; no aplicar en origen. Si falta un tramo, calcular pérdida, HOLD y escalar.

## 3. Crear copia de aula
Sólo base propia y nueva, ruta validada que **no existe**, espacio disponible, servidor SQL con acceso, sin datos reales. No INIT/FORMAT/REPLACE. COPY_ONLY evita modificar base diferencial, CHECKSUM ayuda detectar ciertos problemas, no sustituye restore.
~~~sql
BACKUP DATABASE [lab27_src]
TO DISK = N'C:\Lab27\nuevo\lab27_src.bak'
WITH COPY_ONLY, CHECKSUM, STATS = 10;
~~~
Registrar inicio, fin, tamaño, destino, versión, hash (si se tiene copia en almacén propio), cifrado y custodio. No exportar credenciales. Si backup falla, conservar error acotado, no declarar éxito.

## 4. Inspeccionar sin restaurar
~~~sql
RESTORE HEADERONLY FROM DISK = N'C:\Lab27\nuevo\lab27_src.bak';
RESTORE FILELISTONLY FROM DISK = N'C:\Lab27\nuevo\lab27_src.bak';
RESTORE VERIFYONLY FROM DISK = N'C:\Lab27\nuevo\lab27_src.bak' WITH CHECKSUM;
~~~
HEADERONLY: tipo, LSN, fecha, posición, base y versiones. FILELISTONLY: nombres lógicos/grupos y rutas antiguas para planificar MOVE. VERIFYONLY no garantiza integridad de negocio, compatibilidad, espacio final ni todos los controles de archivo. CHECKSUM en este ejemplo corresponde al backup que se generó con checksum; comprobar antes en otros formatos. No publicar paths de producción.

## 5. Restaurar en destino limpio
Destino separado, autorizado, nombre nuevo, directorio propio vacío, rutas y archivos nuevos, sin conexiones de apps ni egress, permisos mínimos, backup conocido. Los nombres lógicos deben sustituirse por los que FILELISTONLY confirmó; no copiar literalmente si difieren. Si existe destino, STOP. No usar REPLACE ni eliminar archivos.
~~~sql
RESTORE DATABASE [lab27_restore]
FROM DISK = N'C:\Lab27\nuevo\lab27_src.bak'
WITH MOVE N'LOGICAL_DATA_CONFIRMED' TO N'C:\Lab27\restore\lab27_restore.mdf',
     MOVE N'LOGICAL_LOG_CONFIRMED' TO N'C:\Lab27\restore\lab27_restore.ldf',
     RECOVERY, CHECKSUM, STATS = 10;
DBCC CHECKDB (N'lab27_restore') WITH NO_INFOMSGS;
~~~
Si hay varios archivos, planificar MOVE para cada uno. CHECKDB puede consumir recursos; sólo sandbox. No ejecutar reparación con pérdida de datos. Verificar metadatos y SELECT sintético en destino, **no** origen:
~~~sql
USE [lab27_restore];
SELECT tenant, COUNT_BIG(*) AS n, SUM(units) AS total
FROM dbo.lab27_document GROUP BY tenant ORDER BY tenant;
SELECT tenant, doc_id, status, units
FROM dbo.lab27_document ORDER BY tenant, doc_id;
~~~
Si CHECKDB reporta errores, datos no coinciden o no existe tabla, estado HOLD. Conteos y sumas no garantizan igualdad de filas; comparar claves y valores, pruebas negativas, integridad referencial, consistencia de períodos y otros objetos.

## 6. Softland: criterios de negocio
Inventariar compañías y bases, versión Softland/SQL, collation, SQL Agent, certificados/TDE, logins y SID, permisos, reportes y conectores asociados. Si existe cifrado, llaves/certificados y material de recuperación requieren autoridad separada. Restauración DB no recupera automáticamente estos objetos. En sandbox validar apertura de una compañía ficticia, consulta histórica, saldos/balance por período, integridad de ítems, remuneraciones de prueba, reporte y permisos. Deshabilitar exportación de nómina, envíos, integraciones ERP y jobs con efectos. No migrar, cerrar períodos, reabrir producción o exponer informes. RTO incluye pruebas funcionales; RPO se mide sobre datos de negocio, no mtime del BAK. Legado requiere plan de actualización independiente con fabricante y DBA. Registrar todas las limitaciones y no declarar operación lista sin aprobación del propietario.
