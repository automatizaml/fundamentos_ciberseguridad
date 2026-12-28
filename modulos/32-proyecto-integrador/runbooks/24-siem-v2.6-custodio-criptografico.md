# Runbook 24 · LAB32 v2.6 candidato: custodia criptográfica separada

**Gate producción HOLD.** La v2.5 está integrada en main con sus regresiones y validaciones Prometheus. Esta ampliación es opt-in y sólo para datos sintéticos en una VM Linux descartable. Introduce un proveedor externo **software local** de operaciones criptográficas del archivo histórico, no un KMS certificado, HSM, servicio cloud ni almacenamiento físico independiente. La custodia de las claves de documentos, backup, ledger y auditoría de LAB32 no cambia.

## 1. Por qué separamos la clave del proceso SIEM

En v2.4/v2.5, el worker lee el archivo de claves históricas y efectúa directamente AES-GCM. Una vulnerabilidad en ese proceso podría exponer material de clave y permitir descifrar fuera del sistema incluso después de revocar su acceso. Separar la operación criptográfica del material reduce ese riesgo: la API/worker usa un descriptor con generación y ancla pública de alta entropía, y solicita encrypt/decrypt al custodio, que es quien posee las claves.

Esto **no** evita que un software autorizado comprometido solicite descifrados mientras conserve autorización. Tampoco protege frente al custodio comprometido, root, kernel, volcado de memoria del custodio, o compromiso del mismo UID en un fixture de pruebas. Para producción se requiere aislamiento real, autenticación de workload, controles de identidad y auditoría independiente, límites por tenant/recurso, KMS/HSM externo y un diseño de continuidad.

```mermaid
flowchart LR
 A[API lector] -->|decrypt / describe| S[Socket Unix restringido]
 W[Worker escritor] -->|encrypt / decrypt / describe| S
 S --> B[Broker custodia / UID separado]
 K[Archivos generación 0..N / 0700] --> B
 D[SQL: generación + ancla] --> A
 D --> W
 B -->|ciphertext / plaintext| S
 W --> O[S3 dual / outbox]
 O --> A
 X[UID no autorizado] -. rechazado .-> S
```

### Aislamiento por roles

| Rol | Describe | Encrypt | Decrypt | Exportar clave | Modificar claves |
|---|---|---|---|---|---|
| Lector (UID autorizado) | Sí | No | Sí | No | No |
| Escritor (UID autorizado) | Sí | Sí | Sí, verificación de publicación | No | No |
| UID no autorizado | No | No | No | No | No |
| Operador custodio, fuera del protocolo | No implica acceso a la aplicación | Fuera de alcance | Fuera de alcance | Administra archivos privados de laboratorio | Sólo procedimiento offline v2.4, no implementado para modo remoto |

El broker mantiene ACL por UID de Linux con SO_PEERCRED, no confía en un nombre de usuario o UID enviado en JSON. El cliente también verifica el UID del servidor antes de enviar plaintext. Un usuario con acceso al socket, pero no incluido en la ACL, no recibe ni metadata. Un lector puede descifrar archivos de ambos tenants porque el proceso de lectura existente de LAB32 sirve ambos: no se declara aislamiento criptográfico independiente por tenant.

## 2. Compatibilidad, integridad y esquema

La interfaz interna de historia acepta ahora el Schedule de v2.4 o un descriptor RemoteSchedule. El tipo remoto no contiene las llaves ni permite `material()`. No se cambia el formato histórico: generación 0 conserva LAB32V1; generaciones 1..16 conservan LAB32V2 con la misma AAD de historia.

El broker se inicia con un Schedule ya rotado (generación >=1). El ancla SQL de v2.4 compromete la lista ordenada de huellas SHA-256 de claves aleatorias de 256 bits. Se verifica contra generación, ancla y huellas del broker; no usar este esquema con secretos de baja entropía. El cliente compara huellas de las claves prohibidas de auditoría/backup/datos/ledger/limiter sin pedir material de archivo. No se publican huellas por HTTP. La generación y ancla se comprueban en cada solicitud y en los controles SQL de claim, confirmación, consulta y scrub.

El archivo privado `history.kms.json` activa el modo remoto explícitamente. Contiene únicamente versión, directorio de socket absoluto, UID esperado, generación y ancla; se crea exclusivamente de forma offline. No se admite tener a la vez el descriptor y archivos locales de claves. Si falla el broker o su configuración, el sistema no recurre a un proveedor alternativo. La política no protege contra una restauración maliciosa simultánea de configuración, SQL y material de claves por un administrador privilegiado; la autoridad del ancla externa sigue siendo necesaria.

### Protocolo restringido

Socket AF_UNIX, ruta fija relativa a directorio de socket, directorio propiedad del custodio sin escritura de grupo ni acceso público, archivo socket 0660. En separación real de UIDs, usar un grupo dedicado y directorio 2750 para herencia de grupo y tránsito sin permitir reemplazar socket. No hay TCP, puerto público, URLs de usuario, comandos arbitrarios, exportación ni rotación remota. Los ancestros de ruta deben ser confiables, sin directorios que usuarios no autorizados puedan reemplazar; los directorios propios no deben contener symlinks.

Los mensajes JSON canónicos tienen prefijo de longitud de 4 bytes, límite de frame y payload base64 acotados por MAX_BLOB, timeout total de 3 s por conexión, sin reintentos automáticos ni detalles del error. Sólo se admite una solicitud de describe, encrypt o decrypt. Encrypt/decrypt requieren AAD estricto `lab32/history/v1/lab-[ab]/<batch sha256>`; se rechazan otros dominios, generación obsoleta, adelantada o ancla distinta. La comprobación del AEAD impide cambiar propósito/tenant/batch. El broker procesa conexiones de forma serial con backlog acotado: un cliente autorizado puede causar saturación; no es una garantía de disponibilidad ni un servicio de alto rendimiento.

## 3. Migración offline del laboratorio

Prerrequisitos: instancia SQLite propia de aula, archivo histórico ya activo y con generación >=1 de runbook 22, scrub íntegro, backup coordinado y ancla/ledger/keys custodiados externamente. Mantener material histórico archivado en custodia independiente para restauraciones antiguas. No borrar archivos para resolver un fallo.

1. Detener API, worker histórico y monitor. Confirmar por separado que no hay procesos usando llaves locales.
2. Crear bajo la identidad del custodio un directorio nuevo de claves modo 0700 separado del directorio de socket y del directorio de aplicación. Preparar copia verificada de todos los archivos `history.key` y `history.keys.NN.json` mediante un operador autorizado. Verificar continuidad, permisos y ancla con procedimiento v2.4.
3. Poner en cuarentena la copia local mediante un procedimiento autorizado que la retire del directorio de la instancia y del alcance del UID de la aplicación, **sin borrar ni perder** material de recuperación. No mover claves de un entorno de producción ni adquirir identidades privilegiadas desde esta guía. En el fixture de mismo UID esto es separación de funciones, no de permisos.
4. Como custodio no root, crear el directorio de socket confiable y ejecutar lo siguiente (rutas absolutas privadas ilustrativas; reemplazar variables por IDs reales de los usuarios de laboratorio):

```bash
python -m app.history_kms --authorized-disposable-linux-vm serve \
  --keys-dir /ruta/custodio/keys \
  --socket-dir /ruta/custodio/socket \
  --reader-uid "$UID_LECTOR" --writer-uid "$UID_WORKER"
```

5. Como UID de la instancia SQLite, aún offline, activar el descriptor exclusivo. Este comando lee el pin de SQL, consulta el custodio, verifica identidad y compromiso, comprueba no reutilización de claves y marca reinicio necesario; no modifica SQL ni S3.

```bash
python -m app.history_kms --authorized-disposable-linux-vm configure \
  --dir /ruta/instancia \
  --socket-dir /ruta/custodio/socket \
  --server-uid "$UID_CUSTODIO" \
  --offline-api-and-workers-stopped
```

6. Ejecutar scrub completo mediante el UID autorizado y verificar igualdad de conteos y bytes de los objetos anteriores. Arrancar API/worker/monitor sólo tras confirmación. Probar una nueva publicación y el reporte de historial. Mantener configuración privada y comprobar que los UIDs de app no pueden leer las llaves del custodio.

La CLI local para rotación/resume **rechaza modo remoto**. No se implementó reconfiguración dinámica, cambio de pin, renovación ni destrucción. La migración manual de material previamente exportable no lo vuelve retroactivamente no exportado. Para una rotación posterior se requiere un protocolo de aprobación dual, prueba de claves y cambio CAS de pin con rollback no destruyendo evidencia.

## 4. Restauración y fallos

- Las consultas archivadas, los nuevos lotes y scrubs utilizan el custodio; si el proceso cae, `matches` deja de acreditar disponibilidad y se bloquean operaciones. Se conserva outbox y se reutiliza el ciphertext ganador tras reiniciar el mismo custodio. Las operaciones que no requieren archivo conservan su propio contrato; una caída del broker puede afectar disponibilidad del módulo histórico completo.
- Los bundles coordinados siguen conteniendo DB y objetos cifrados. El descriptor de runtime y las claves históricas no se copian en el candidato; se pasa un proveedor válido a la verificación y la restauración permanece RESTORE_PENDING. No se promociona.
- La v2.5 clasifica un fallo de observación como ERROR/HOLD o snapshot no fresca, no como sano. No se añadió un canal separado de autorización o auditoría del KMS.
- Si se detecta un socket residual, no se elimina automáticamente: comprobar proceso/propiedad/inodo como custodio y aplicar procedimiento controlado. El broker sólo elimina su propio socket cuando termina normalmente. No crear rutas bajo directorios no confiables.
- Esta funcionalidad sólo se valida con SQLite y discos del fixture; las rutas PG/S3 reutilizan la interfaz, pero no se declaran comprobadas en v2.6.

## 5. Pruebas reproducibles

```bash
python -m unittest tests.test_history_kms -v
LAB32_REQUIRE_UNIX=1 python -m unittest discover -s tests -q
```

Las cuatro pruebas unitarias del núcleo cubren AES real, compatibilidad, ACL, alcance AAD, pin, huellas y rechazo de exportación. Diez pruebas adicionales requieren AF_UNIX nativo y un proceso de custodia separado: archivo legado, nuevo lote, scrub, backup/restauración, interrupción tras publicación, replay, ACL, archivo local mixto, frame hostil y permisos. En el executor local AF_UNIX está restringido por el sandbox y la clase nativa se omite de forma explícita; CI establece LAB32_REQUIRE_UNIX para que esa omisión sea fallo. La aceptación de UIDs independientes provisiona identidades únicamente en una VM descartable GitHub-hosted y verifica falta de permisos de lectura de llaves, escritor, lector y UID no autorizado con acceso al socket.

**Registro local:** 360 pruebas ejecutadas en 101,845 s sin fallos, clase nativa omitida por EPERM (10 casos reservados para CI obligatorio); 4 pruebas de núcleo aprobadas. Sintaxis Python y shell comprobada. La clase nativa se ejecutó en CI obligatorio y pasó.

## 6. Próxima fase

Proveedor de operaciones realmente externo (p. ej. motor transit o HSM con API mantenida); usar identidad de máquina de corto plazo, TLS mutuo, políticas verificables por tenant y propósito, anclaje/auditoría independiente, rotación aprobada por dos operadores y simulacro de restauración con material/control de claves segregado. Medir latencia, concurrencia, límites y comportamiento ante caída de cada dominio. No implementar servicios criptográficos propios como sustituto de un KMS/HSM certificado sin evaluación formal.


## 7. Evidencia final del candidato

[Run de GitHub Actions 52206427709](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52206427709), commit de código `3de0385b97c815bfe768cc397c6b94cb0407bc68`: 2/2 jobs PASS. Regresión 370/370 en 95,926 s sin omisiones; aceptación de UIDs independientes: CUSTODIAN_SOCKET_READY, READER_READ_ONLY_PASS, UNAUTHORIZED_UID_DENIED, UID_ISOLATION_PASS. Las dos ejecuciones iniciales fallaron porque el orquestador intentó comprobar el socket sin permisos de grupo y el SQLite clonado del test tenía modo 0644; se corrigieron los fixtures sin debilitar los controles. Se verificó también el comando CLI con identidad de tipo canónica. El guard de permisos rechaza SQLite no privado, incluso en prueba. La aceptación de UIDs no equivale a HSM ni a dos hosts independientes. Gate HOLD.
