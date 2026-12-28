# Runbook 21 · Custodia distribuida, inmutabilidad y restauración coordinada

**LAB32 v2.3.** Dos tenants ficticios, datos exclusivamente sintéticos y VM Linux aislada propia. No ejecutar sobre buckets, servidores o datos reales. Gate de producción HOLD.

## Objetivos verificables

1. Diferenciar integridad criptográfica, versionado, WORM, replicación y backup.
2. Demostrar creación exclusiva S3 y retención de una versión concreta.
3. Interrumpir una réplica propia, verificar que el outbox permanece y reintentar con la misma evidencia.
4. Distinguir una indisponibilidad de una discrepancia de integridad; no silenciar la segunda.
5. Construir un backup coordinado SQLite y restaurarlo sin los servicios de objetos.
6. Entender el alcance de la aceptación lógica PostgreSQL y qué se necesita para DR distribuido real.

Prerrequisitos: [Runbook 19](19-siem-v2.1-evidencia-historica-pitr.md), [Runbook 20](20-siem-v2.2-historia-continua.md), transacciones, índices, AES-GCM, HMAC, RLS y roles.

## 1. Problema de confianza y punto de pérdida

v2.2 cierra una ventana de pérdida: una poda no puede borrar un evento sin copiarlo a outbox dentro del mismo commit. El worker publica y verifica un objeto, después confirma su referencia y retira la copia pendiente dentro de una segunda transacción. Sin embargo, base caliente, outbox, índice, claves y objeto todavía podían compartir disco, máquina y dueño. La pérdida completa o el compromiso del servidor podía afectar a todas esas capas.

No basta con copiar dos directorios en el mismo SSD. Un dominio de fallo define los componentes expuestos a un mismo riesgo: alimentación, disco, máquina, hipervisor, red, credencial, administrador, región o proveedor. El fixture usa dos servicios S3 independientes con dos volúmenes y credenciales distintas, pero ambos corren en el mismo runner. Se prueban semántica del protocolo y caída de un servicio, no independencia física ni recuperación regional.

| Control | Qué demuestra | Qué no demuestra |
|---|---|---|
| AES-GCM | Confidencialidad y autenticidad del contenido para su contexto | Disponibilidad del soporte o clave |
| HMAC de evento/lote | Correspondencia con el estado autenticado | Que el emisor haya reportado toda la realidad |
| SHA-256 externo | Identidad de un artefacto esperado | Inmutabilidad de la infraestructura |
| Versionado S3 | Identidades distintas de versiones | Que una versión no pueda borrarse |
| Object Lock COMPLIANCE | Protección de una versión durante su retención | Que el nombre lógico nunca apunte a otra versión |
| PUT condicional | Evitar otra versión actual cuando ya existe una | Recuperación de objeto ausente |
| Dos copias verificadas | Supervivencia a indisponibilidad de una réplica según supuestos | Independencia física/administrativa |
| Backup coordinado | Conjunto recuperable de DB y objetos en un corte | Supervivencia de cambios posteriores |

## 2. Arquitectura

```mermaid
flowchart LR
 H[Eventos hot] -->|Copia y poda en un commit| Q[Outbox]
 Q --> W[Worker de custodia]
 W -->|PUT condicional| A[(S3 A)]
 W -->|Mismo ciphertext| B[(S3 B)]
 A --> V[Verificar versión, retención y bytes]
 B --> V
 V -->|Dos copias OK| I[Commit índice y retiro outbox]
 I --> S[Consulta autorizada]
 A --> S
 B --> S
 I --> C[Backup coordinado]
 A --> C
 B --> C
 C --> D[Bundle cifrado independiente]
 D --> R[Restore en cuarentena]
```

El contrato no supone una transacción ACID distribuida entre SQL y S3. El commit de outbox y la confirmación del índice siguen siendo SQL. Entre ellos ocurre publicación idempotente de objetos. Si falla cualquier validación no se confirma el índice ni se retira evidencia de outbox. Pueden quedar objetos huérfanos completos tras caída; se preservan. No se borran para reparar automáticamente.

## 3. Vinculación persistente

Una instalación activa de v2.2 no puede cambiar de almacén a dos buckets sin verificar y migrar todos los objetos previos. La tabla opcional `history_custody` registra una identidad `dual-s3:<namespace>` aleatoria offline antes de activar una política. Los esquemas base SQLite 8, PG 9 y extensión history 1 se mantienen. Es sólo para instancias de aula nuevas, sin política activa.

La base compara la identidad con la configuración de almacén antes de activar una política, consultar, tomar claim, confirmar y durante scrub. Eliminar por error la configuración remota e intentar un almacén local no permite seguir escribiendo: la base conserva el binding. No existe migración inversa automática ni escritura degradada a disco local.

PG instala `22-history-custody.sql` después de la extensión 21, sólo en fixture detenido y preparado; API y worker reciben SELECT, no UPDATE o DELETE sobre la identidad. RLS de las tablas de historia sigue en vigor. El propietario del motor y operador de infraestructura quedan fuera de esta frontera. La identidad no certifica una máquina física ni un certificado de servidor.

## 4. Protocolo S3: concurrencia y Object Lock

S3 no es un filesystem POSIX. PUT escribe bytes en una clave lógica. El versionado puede crear otro objeto protegido con el mismo nombre. Object Lock se aplica a una **versión**, no al nombre. No se implementa la secuencia insegura "HEAD, si falta, PUT sin condición": dos workers podrían observar ausencia a la vez.

El cliente usa SigV4 y el encabezado condicional `If-None-Match: *`. El servidor decide el ganador. Conflictos 409/412 y una terminación de transporte ambigua provocan intento de lectura de la versión ganadora. Si la lectura no es comprobable, no se confirma SQL. El cliente nunca emite un PUT incondicional ni reemplaza un objeto para reintentar el mismo lote.

```python
# Esquema pedagógico de app/custody.py:
first = primary.put_once(tenant, batch_id, encrypted_candidate)
second = secondary.put_once(tenant, batch_id, first)
require(first == second, "CUSTODY_DIVERGED")
# drain() todavía verifica AEAD, contenido original y estado SQL.
```

El nonce AES-GCM es aleatorio. Dos workers pueden generar ciphertext distinto para el mismo plaintext. Por eso se determina el ganador de A y B recibe exactamente sus bytes; ambos participantes de la carrera replican el mismo ganador. El digest de DB se calcula sobre ese ciphertext una vez verificado su contenido. Una divergencia en B no se resuelve sobrescribiendo: se declara HOLD incluso si el contenido lógico pudiera ser igual.

Para cada GET se limita tamaño y lectura, se exige VersionId no nulo, se consulta retención de esa versión y se comprueba COMPLIANCE y fecha vigente. El bucket de prueba tiene retención por defecto de un día; ventana admitida hasta ocho días por reloj y mínimo 60 segundos por delante. No se concede al worker PutObjectRetention, bypass ni eliminación. La versión rechaza protecciones vencidas también en lectura: requiere renovación/ciclo de vida en una etapa posterior, no se promete disponibilidad indefinida.

Un administrador con permiso de PUT incondicional puede crear otra versión: Object Lock no impide el sombreado del nombre por una nueva versión. El digest anclado a DB y comparación de copias detectan el cambio si altera bytes; no existe selección histórica automática por IDs de versión guardados en DB. Registrar dichos IDs y recibos externos de cada réplica es una mejora necesaria. La prueba de WORM es la negativa de borrar una versión protegida, no una garantía de que el bucket nunca pueda recibir nuevas versiones, ni de que el operador físico no pueda destruir el volumen. El fixture distingue un error específico de bloqueo WORM (MinIO: InvalidRequest/HTTP 400 y mensaje WORM protected) de una denegación IAM (AccessDenied/HTTP 403); tras los intentos prohibidos vuelve a enumerar las versiones y verifica los bytes originales. Un simple código HTTP de error no es evidencia suficiente de inmutabilidad. Para evaluar IAM en PutObjectRetention, la prueba solicita aumentar (no reducir) el plazo COMPLIANCE: debe ser rechazado al worker, preservar la retención anterior y permitir la misma solicitud al administrador de prueba. El rechazo de una reducción prohibida podría provenir de WORM aun si el usuario tuviera permisos IAM excesivos.

## 5. Roles, secretos y endpoints

| Identidad | Facultades fixture |
|---|---|
| Administrador del bucket | Crear bucket con Object Lock, retención y usuarios; no se entrega al SIEM |
| API lectura A/B | GetObject, GetObjectVersion, GetObjectRetention para su bucket |
| Worker escritura A/B | Los anteriores más PutObject |
| PG runtime/worker | Permisos RLS del SIEM, sin administrar Object Lock |
| Custodio backup | Almacén independiente, anclas y claves por separado |

El cliente no usa la cadena ambiental de credenciales AWS ni acepta endpoints del usuario HTTP. Los únicos endpoints son 127.0.0.1:59001 y 127.0.0.1:59002, HTTP loopback explícito de un fixture sintético; la red real requiere TLS verificable, identidad, filtrado de egress y un proveedor mantenido. No se administran buckets reales.

JSON privado `history.s3.read.json` y `history.s3.write.json` (0600, excluidos de Git) contienen namespace hexadecimal de 32 caracteres y dos stores ordenados, cada uno con endpoint, bucket, access, secret. Nombres de bucket: lab32-{namespace}-a y lab32-{namespace}-b. El loader rechaza campos extra, endpoints fuera del contrato, reutilización de credenciales entre réplicas y JSON no canónico. El API carga sólo lectura y el worker sólo escritura. El operador real debe separar usuarios/ACL del sistema: si ambos procesos comparten UID, ese UID puede leer ambos ficheros. Esta versión separa las facultades de S3 y los cargadores, no garantiza esa segregación física. Ninguna credencial se publica.

## 6. Matriz de interrupciones y salud

| Observación | Nueva confirmación | Lectura de lote confirmado |
|---|---|---|
| Copias idénticas, protegidas y verificadas | Sí | Sí |
| A publicada, B no disponible | No; permanece outbox | A |
| B luego disponible | Sólo tras coincidencia | Sí |
| A no disponible, B confirmada | No | B |
| Ambas no disponibles | No | HOLD |
| Divergencia entre objetos | No | HOLD, no elegir por conveniencia |
| Objeto ausente o acceso rechazado | No | HOLD |
| Retención vencida o inválida | No | HOLD |
| Pérdida DB y ambos S3 | No | Requiere backup y claves externas |

La conmutación de lectura es sólo por fallo de transporte, no por ausencia, corrupción, permisos o retención incorrecta. Cada lectura sigue verificando la evidencia anclada en DB. El scrub exige ambas copias: un resultado degradado no equivale a salud íntegra. El campo available de la interfaz indica compatibilidad de configuración, no una prueba instantánea de conectividad. La interfaz muestra modo y número de copias requeridas, sin inventar telemetría.

## 7. Copia coordinada SQLite

No se necesita un snapshot simultáneo ACID de DB y dos almacenes S3. Primero se toma un snapshot consistente mediante API backup SQLite. Ese corte fija qué lotes están confirmados y sus hashes, qué filas aún están pendientes y qué sigue caliente. No se copian archivos WAL crudos. Los objetos no son eliminados por el SIEM, de modo que pueden copiarse después del corte si siguen disponibles. Si un objeto no se puede verificar, la copia no termina. Cambios SQL posteriores no pertenecen al mismo backup.

Cada objeto del snapshot se lee de ambas réplicas, se verifica igualdad de bytes y se escribe una copia en el bundle. Se hace scrub completo de esa copia privada, se verifica MAC de hot, identidad única entre tiers, cantidad de pendientes y cadena audit. Cotas deliberadas: DB 16 MiB, 2.048 objetos, 128 MiB de ciphertext acumulado, manifiesto 1 MiB. No se eliminan objetos o eventos originales para liberar espacio.

```
bundle/
  database.enc
  manifest.enc
  objects/
    lab-a-<batch>.enc
    lab-b-<batch>.enc
```

La DB cifrada emplea la clave backup y AAD del ID del bundle. Los objetos se copian con su ciphertext original, clave historia y contexto original. El manifiesto sellado incluye identidad del almacén, digests, tamaños, inventario, contadores y auditoría; se escribe al final después del fsync. El SHA-256 devuelto del manifiesto se guarda **externamente**, de modo autenticado por un custodio. Guardarlo solamente junto a la copia no protege frente a sustitución coordinada de un snapshot viejo.

No se incluyen clave historia, keyring (audit, backup, ledger, claves de documentos) ni ledger de supresiones posterior. Si se pierde el material criptográfico, cifrar bien no permite recuperación. La clave historia ha de ser distinta de todas las demás; este procedimiento comprueba no reutilización. En producción se necesitan custodia independiente, rotación por versión y procedimiento de recuperación de claves.

## 8. Restauración en cuarentena

El restore exige ancla externa, ledger autenticado independiente, claves legítimas y destino nuevo privado. Verifica manifiesto, dump de DB, integridad SQLite, inventario completo, MAC de eventos y objetos, localizadores y audit. No necesita los servidores S3. Reaplica las supresiones suministradas y aplica cuarentena: revoca sesiones, elimina credenciales de agentes y alta/recuperación MFA, deshabilita activos, retiene colas y declara desconocidas señales SOC no resueltas. No incluye las claves en candidato. No hay comando de promoción.

El candidato contiene DB RESTORE_PENDING, objetos cifrados locales y marcador recovery.json. Un candidato parcial sin marcador no es un restore certificado. El binding remoto se conserva: los objetos copiados **no** constituyen un almacén operacional reemplazante. Reponer un par de almacenes perdido exige migración específica, verificación de retención nueva y autorización externa. Un ledger autenticado por MAC no es necesariamente el último: el custodio debe demostrar actualidad antes de una futura promoción.

### PostgreSQL

El fixture PG usa un clúster preparado con aplicación y workers detenidos. Conserva el estado de siete tablas (política, batch, outbox, índice, binding, eventos y audit), copia los objetos autenticados de ambas réplicas, cifra un pg_dump lógico y sella el manifiesto. Desconecta ambos servicios de objetos y restaura una DB independiente dentro del mismo clúster, compara exactamente los datos de las siete tablas y digests. Revoca CONNECT a los roles runtime y worker antes del pg_restore, aplica cuarentena y conserva origen LAB_READY. Se exige cero documentos/supresiones para este ejercicio; no es reaplicación genérica de ledger PG. El manifiesto/ancla, dump y objetos permanecen sólo en fixture privado efímero, no un servicio de backup PG.

No se prueba backup lógico con escritores activos, snapshot exportado, restauración distribuida en otro clúster físico, WAL coordinado, failover ni restauración de documentos reales. PITR v2.1 sigue independiente: para combinar WAL y S3, la retención debe cubrir cada estado recuperable y todas sus referencias; se necesita ancla externa.

## 9. Laboratorios y comandos

Desde este módulo, VM Linux aislada, usuario no root. Requisitos del runbook 01 y SDK opcional en venv: `python -m pip install -r requirements-custody.txt`. Nunca usar Docker remoto ni cuenta S3 real.

| Comando | Tipo | Resultado esperado |
|---|---|---|
| `python -m unittest tests.test_custody -v` | fixture local | 10 pruebas, dos dirs reales + transporte simulado |
| `python -m unittest discover -s tests -q` | fixture local | regresión completa |
| `python -m compileall -q app` | local | sintaxis Python |
| `node --check app/web_static/app.js` | lectura | sintaxis JS |
| `python -m app.custody_native --authorized-disposable-linux-vm` | procesos efímeros propios | S3, WORM, carrera, caída y restore SQLite |
| `python -m app.staging prepare --authorized-disposable-linux-vm` | fixture PG nuevo | preparación |
| `python -m app.staging bootstrap --authorized-disposable-linux-vm` | fixture PG nuevo | PG 17 |
| `python -m app.custody_native --pg-stage --authorized-disposable-linux-vm` | fixture PG detenido propio | aceptación PG y S3, dump+restore |
| `python -m app.staging stop --authorized-disposable-linux-vm` | detención propia | no borra recursos ajenos |

El fixture administra dos procesos MinIO por PID propio, directorios efímeros privados, puertos loopback y credenciales aleatorias. Compilar desde fuente fijada (CI): MinIO Community RELEASE.2025-10-15T17-29-55Z y mc RELEASE.2025-04-16T18-13-26Z. La etiqueta previa de imagen no pudo descargarse; la edición Community fue archivada y la versión de fuente de octubre corrige la vulnerabilidad de STS documentada. No se usa STS ni endpoints externos. **No recomendar esta edición archivada para un servicio real.** Es fixture de semántica S3; elegir proveedor mantenido y verificar seguridad, versión y licencias antes de producción.

```bash
umask 077
mkdir .lab32-bin
export GOBIN="$PWD/.lab32-bin"
export GOTOOLCHAIN=auto
go install github.com/minio/minio@RELEASE.2025-10-15T17-29-55Z
go install github.com/minio/mc@RELEASE.2025-04-16T18-13-26Z
```

Operación SQLite offline con instancia nueva preparada por el custodio (configuraciones privadas y clave externa; activar sólo después del binding):

```bash
umask 077
python -m app.custody_cli bind --dir .lab32 --authorized-disposable-linux-vm
python -m app.history_worker once --dir .lab32 --authorized-disposable-linux-vm
python -m app.history_worker scrub --dir .lab32 --authorized-disposable-linux-vm
python -m app.custody_cli backup --dir .lab32 --dest .lab32-backup --authorized-disposable-linux-vm
python -m app.custody_cli ledger --dir .lab32 --dest .lab32-ledger --authorized-disposable-linux-vm
# ANCHOR_VERIFICADO: ancla previamente guardada en custodia independiente.
# .lab32-custodia: directorio privado con keys.json e history.key legítimas.
python -m app.custody_cli restore --dir .lab32-custodia --bundle .lab32-backup \
  --anchor "$ANCHOR_VERIFICADO" --ledger .lab32-ledger \
  --dest .lab32-custodia/candidato --authorized-disposable-linux-vm
```

No ejecutar estos últimos comandos sin configuración nueva y autorizada. El fixture nativo es autocontenido; destruye sus datos efímeros y no deja credenciales reutilizables.

### Ejercicios guiados

- Ejecutar test_no_commit_with_one_copy_then_resume_same_bytes. Detener B, examinar pending, recuperar B, comparar ciphertext. Explicar por qué PUT 200 no basta.
- Ejecutar test_degraded_read_but_full_scrub_requires_two. Diferenciar política de lectura y confirmación. Proponer una alerta por edad del último scrub satisfactorio.
- Ejecutar test_divergence_not_masked_by_other_copy. Alterar un byte de un archivo sintético. La consulta debe fallar aunque A siga correcta. Explicar por qué no reparar automáticamente.
- Ejecutar test_bundle_restore_after_both_remote_unavailable. Recuperar hot, outbox y archive. Dos copias de objetos por sí solas no reconstituyen el índice SQL.
- Examinar prueba nativa de un solo VersionId por objeto tras carrera y rechazo de borrado explícito. No generalizar a proveedores no probados.
- Dimensionar: 100.000 filas y lotes llenos de 128 requieren aproximadamente 782 objetos por tenant; con promedio de 20 filas son 5.000. Dos copias duplican bytes y operaciones. El límite de 2.048 objetos del bundle puede bloquear antes que la cuota por filas. No se afirma rendimiento ni coste a partir de este fixture.

## Evidencia de aceptación reproducible

[GitHub Actions 52191711294](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52191711294), código `8be48350493ed51fa2e2b1de56e4f87f9ca32aac`: cuatro jobs PASS. Regresión 339 tests en 88,170 s; Chromium real (0 errores JS, 0 solicitudes externas); dos MinIO reales con SQLite y PostgreSQL 17. Cada backend verificó 48 filas exactas (24 por tenant), caída de la segunda réplica antes de confirmar, reintento, concurrencia, una versión por objeto y réplica, WORM y permisos; la caída de la primera permite lectura degradada y bloquea scrub. SQLite restauró las 48 filas sin ninguno de los dos procesos S3; PG congelado restauró 7 tablas exactas y 2 objetos cifrados, en cuarentena y sin acceso de roles de ejecución.

Las primeras revisiones no se aprobaron: disponibilidad de imagen upstream y dos aserciones de aceptación fueron corregidas sin quitar las salvaguardas. Véase [registro de pruebas](../registro-pruebas.md). No se ha certificado el SLA, ni un despliegue en dos instalaciones independientes.

## 10. Referencias y roadmap

Fuentes primarias consultadas 27-12-2026:

- AWS [Conditional writes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html), [Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html), [Enforce conditional writes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes-enforce.html). La política de enforcement específica AWS no se presume compatible con el fixture.
- MinIO [Object locking and immutability](https://docs.min.io/aistor/administration/object-locking-and-immutability/). Documentación AIStor como referencia de semántica, no equivalencia con Community.
- MinIO Community [releases](https://github.com/minio/minio/releases), [aviso de privilegios STS](https://github.com/minio/minio/security/advisories/GHSA-jjjj-jwhf-8rgr). Evidencia del mantenimiento y corrección en la versión fuente seleccionada.

Pendientes: proveedor mantenido, persistencia de VersionId y recibos por réplica externos, métricas de lag/salud/fecha de retención, rotación de claves versionada sin mutar WORM, KMS y segregación de UID, dominios físicos/cuentas independientes, WAL coordinado y failover de todo el SIEM. No se promete SLA, RPO/RTO, cumplimiento legal ni seguridad absoluta.
