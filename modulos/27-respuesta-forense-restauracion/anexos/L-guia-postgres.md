# Manual de backup y restauración PostgreSQL 17 para laboratorio SaaS

[Índice](../README.md) · [PostgreSQL](../29-postgres.md) · [RPO/RTO](../26-recuperacion.md)

**Estado:** sólo backup SQLite real ejecutado. PostgreSQL 17, pg_dump, pg_restore, pg_verifybackup, servidor, PITR, Odoo, Qdrant, Docker y VPS no ejecutados ni consultados. Los comandos siguientes son referencias para cluster propio **preaprovisionado**, aislado, datos sintéticos, usuario de aula sin privilegios globales y destino nuevo. No conectar a hosts reales, no reutilizar credenciales ni PII. No ejecutar si no se verifica identidad del cluster destino, versión soportada, espacio y permisos. No instalar plataformas en este turno.

## 1. Elegir método y definir punto válido

| Necesidad | Técnica | Límite |
|---|---|---|
| Restaurar esquema/datos lógicos DB de aula | pg_dump custom y pg_restore | No todo cluster/roles/tablespaces; no PITR desde dump |
| Restaurar cluster físico | base backup compatible y manifiesto | Dependiente de versión y entorno |
| Recuperar instante anterior | base válida + WAL continuo + target | Falta WAL/versión/consistencia impide recuperar |
| Recuperar aplicación SaaS | DB consistente + objetos/filestore/corpus + roles/config + dependencias | DB sola no garantiza servicio |
| Cambiar infraestructura | plan de migración/restauración, compatibilidad, validación | No mezclar migración con emergencia sin decisión |

RPO objetivo no frecuencia del cron: se mide hasta último punto *validado*. RTO hasta operación restituida y aceptada. El catálogo debe vincular asset/DB/tenant, versión, método, inicio/fin, point, digest, tamaño, identidades/roles respaldados por proceso autorizado, destino/retención, owner y último restore probado. Backups contienen datos de clientes: cifrado y acceso segregado, credencial de recuperación protegida, política de residencia y hold. No copiar archivos de datos de un Postgres vivo como método. La réplica replica cambios, no reemplaza backup.

## 2. Preparar sandbox sin producción

Dos clusters/DB de aula separados o un cluster descartable con dos DB ficticias aisladas, según presupuesto. Idealmente origen y destino físicamente separados; propietario de aula crea DB source lab27_src, y destino nuevo lab27_restore después de inspección de colisión. Crear usuarios de mínimos permisos según prueba, no superuser de servidor real. Conectar sólo por socket/host privado de VM, verificar con consulta de higiene y nombre DB, versión, usuario y servidor en consola. No pegar secretos en URI, línea de comando, .env de repo, PGPASSWORD o logs. Usar método autenticado de aula aprobado (perfil de conexión configurado y no compartido) y verificar que orig_lab y dest_lab referencian exclusivamente entornos sintéticos. Si falta perfil no ejecutar.

Lectura de versión y contexto (pendiente):
~~~bash
pg_dump --version
pg_restore --version
psql --version
psql "service=orig_lab dbname=lab27_src" -X -v ON_ERROR_STOP=1 -c 'SELECT current_database(), current_user, version();'
psql "service=dest_lab dbname=lab27_restore" -X -v ON_ERROR_STOP=1 -c 'SELECT current_database(), current_user;'
~~~
Perfiles son nombres ilustrativos no existentes. Si dest ya contiene datos, **no restaurar**. No permitir que un nombre engañosamente similar apunte a producción. Registrar confirmación del owner y cluster separado, no archivos de credenciales.

Preparar tabla de aula únicamente en DB source nueva (cambio autorizado):
~~~sql
CREATE TABLE lab27_document (
  tenant text NOT NULL, doc_id text NOT NULL, status text NOT NULL,
  PRIMARY KEY (tenant, doc_id)
);
INSERT INTO lab27_document VALUES
  ('a','d1','signed'), ('a','d2','pending'), ('b','d1','pending');
SELECT tenant, count(*) FROM lab27_document GROUP BY tenant ORDER BY tenant;
~~~
Esto no es RLS. Sólo tabla sintética. Para SaaS real M18 muestra RLS/roles; un backup que incluye todos tenants nunca se entrega a cliente ni se restaura en alcance de un tenant sin proceso seguro. No agregar datos reales.

## 3. Backup lógico y manifiesto

En root de curso, crear temporal propio vacío para evidencia de aula. Es necesario que el operador haya confirmado source sintético y conexión correcta. Comandos referencia no ejecutados:
~~~bash
LAB27=$(mktemp -d)
chmod 700 "$LAB27"
pg_dump --dbname="service=orig_lab dbname=lab27_src" --format=custom --file="$LAB27/lab27-src.dump"
pg_restore --list "$LAB27/lab27-src.dump"
sha256sum "$LAB27/lab27-src.dump"
~~~
pg_dump custom crea archivo nuevo en temporal, nunca sobre otro backup. Verificar exit status y logs acotados, fecha/DB/versión/destino; no publicar list de objetos reales. Dump lógico puede contener funciones y SQL que se ejecutará al restaurar, no restaurar origen desconocido. List verifica tabla de contenido, no que todo sea restaurable. Digest identifica bytes, no validez de negocio. La consistencia lógica del dump es snapshot DB, no del filestore u otras DB. Globales como roles/tablespaces requieren procedimiento por DBA; no incluir passwords o dumps globales de producción en curso. En destino aislado recrear roles y extensiones de forma aprobada, comparar versión/ownership. No usar --clean ni --create por ensayo indiscriminado.

## 4. Restaurar a base nueva y verificar

Sólo si DB destination vacía y propia, rol autorizado, sin conexiones app/SMTP/salidas, owner confirma; no restaurar sobre source. 
~~~bash
pg_restore --exit-on-error --no-owner --dbname="service=dest_lab dbname=lab27_restore" "$LAB27/lab27-src.dump"
psql "service=dest_lab dbname=lab27_restore" -X -v ON_ERROR_STOP=1 -c 'SELECT tenant, count(*) FROM lab27_document GROUP BY tenant ORDER BY tenant;'
psql "service=dest_lab dbname=lab27_restore" -X -v ON_ERROR_STOP=1 -c 'SELECT tenant,doc_id,status FROM lab27_document ORDER BY tenant,doc_id;'
~~~
--no-owner evita restituir propietario original; **no garantiza** permisos/ACL apropiados al negocio. ACL, grants, RLS, roles, extensions, funciones y constraints deben validarse por diseño; un archive de origen desconocido puede ejecutar SQL. Usar exclusivamente archive de aula creado arriba, revisión y rol acotado. No ejecutar estos pasos en producción. Restaurar falla si nombres ya existen, no resolver con drop/--clean. Detener y crear nuevo entorno. Revisar tres filas y conteos a2,b1, comparar manifest/digest, tabla exacta y negativos de autorización con dos identidades si RLS se ha diseñado en staging según M18. No afirmar RLS desde la tabla anterior.

Para servicio real: resolver referencias a documentos y filestore, configuración, secretos protegidos por autoridad, identidad, versión compatible de aplicación, extensión, índice vector y trabajos. Desactivar notificaciones, procesos de firma, pagos y agentes externos en staging antes de conectar a copia. No reenviar eventos como side effect. Un SELECT correcto no prueba que autenticación o tenant estén correctos. Pruebas: login ficticio, operación a permitido, b denegado, actor sin permiso, índice salud, referencia a archivo correcto por hash, eventos pendientes sin duplicar, owner. Registrar tiempo restore + retest (RTO) y pérdida lógica (RPO). Gate HOLD hasta validación.

## 5. PITR: construir plan sin ejecutar recuperación real

PostgreSQL 17 [Continuous Archiving and PITR](https://www.postgresql.org/docs/17/continuous-archiving.html). Base backup físico y WAL archivado continuo: el catálogo debe indicar versión exacta, times/LSN/timeline, manifest y segmento disponible; retention y almacén separado. No utilizar comandos para borrar pgdata ni copiar pg_wal vivo. Para restaurar cluster físico se crea destino limpio, compatible y aislado, asignación de tablespaces/storage y configuración de recuperación según manual, target_time o target_lsn revisado por DBA. Comprobar base con pg_verifybackup si manifest compatible, pero no sustituye arranque/restore y consultas. WAL archive corruption/gap o timeline equivocada impide objetivo; no saltar segmentos, no "rellenar" ficheros. Registrar pérdidas y recuperar a otro punto válido aprobado si necesario. En el aula, cadena_backup y replay representan secuencia lógica, no WAL nativo. 
Ejemplo base10, seg11–15 y16–20 verificados, target17. Requiere ambos; si falta seg 16 no se puede prometer target. Para un PITR genuino, seguir documentación oficial de versión y ensayo en ambiente descartable separado con DBA y autorización específica. No crear recovery.signal, cambiar restore_command ni arrancar nodo real en este taller.

## 6. Casos SaaS y acreditación

Firmatraza: DB, objetos PDF y evidencia, identidad/ACL y versión. RPO conjunto y no repetir firma/OTP. Odoo: base y filestore coherentes; validar multiempresa/adjuntos/jobs, backup de módulo/config y versión; no reenviar email/notificación desde staging. Deepquery: corpus, ACL por tenant, metadata, Qdrant derivado, reconstruir con versión de embeddings y scope aprobado, no enviar documentos a modelo externo en aula. Prueba conteos y suma de unidades ficticias por tenant, además comparación exacta de IDs y condiciones funcionales. Backup lógico no reemplaza evidencia original y no prueba validez jurídica. Registrar RPO/RTO medidos y Unknown, restauración incompatible = FAIL, detener. Sólo owner puede aceptar reapertura tras revisión, no se cambia DNS ni proxy.
