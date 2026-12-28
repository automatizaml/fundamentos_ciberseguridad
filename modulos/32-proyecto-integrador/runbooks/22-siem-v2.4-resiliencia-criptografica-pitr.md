# Runbook 22 · SIEM v2.4: ciclo de vida criptográfico, recibos de custodia y recuperación física coordinada

**Estado:** ampliación opt-in de LAB32 v2.3; [CI final 4/4 PASS](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52200724206); datos sintéticos, VM propia descartable, sin root, sin proveedores cloud reales ni secretos empresariales. **Gate producción HOLD**. La ejecución real de cada contrato se registra en [registro de pruebas](../registro-pruebas.md). No confundir una simulación controlada con un SLA.

## 1. Objetivos y prerrequisitos

Al terminar se podrá:

1. Distinguir clave activa, clave histórica y clave de auditoría; explicar por qué no se puede destruir una clave de evidencia aún bajo retención.
2. Rotar la clave de los lotes nuevos sin recifrar ni sobrescribir lotes antiguos, recuperar una publicación pendiente y demostrar fallo cerrado frente a una generación obsoleta.
3. Verificar ambas réplicas, interpretar una alerta de vencimiento, registrar identificadores de versión y detectar una versión nueva con los mismos bytes.
4. Crear un respaldo coordinado, medir el tiempo de la prueba de restauración y verificar evidencia histórica y nueva.
5. Explicar la relación entre un backup físico PG17, los segmentos WAL, un punto de recuperación nombrado y los objetos exactos referenciados en ese punto.
6. Distinguir una restauración validada y en cuarentena de una promoción autorizada y del restablecimiento de servicio.

Prerrequisitos: [runbook 20](20-siem-v2.2-historia-continua.md) (hot/outbox/archive); [runbook 21](21-siem-v2.3-custodia-distribuida.md) (S3, COMPLIANCE, binding); [runbook 19](19-siem-v2.1-evidencia-historica-pitr.md) (WAL/PITR). Python 3.12, SQLite, cryptography; para aceptación nativa PostgreSQL 17, SDK acotado (versión resuelta registrada), Docker local sólo para fixture PG, MinIO Community de fuente fijada sólo como fixture histórico. El código acepta endpoints S3 loopback fijos, no URLs ingresadas por usuario.

## 2. Arquitectura y separación de dominios

```mermaid
flowchart LR
 E[Eventos sintéticos hot] --> O[Outbox transaccional]
 O --> C[Cifrado generación activa]
 K[Archivos privados de claves por generación] --> C
 K --> R[Descifrado según cabecera autenticada]
 D[Binding SQL generación + SHA] --> C
 C --> A[Almacén A COMPLIANCE]
 C --> B[Almacén B COMPLIANCE]
 A --> I[Índice confirmado sólo con dos copias]
 B --> I
 A --> M[Observaciones de versión y retención]
 B --> M
 I --> M
 M --> X[Recibo local autenticado + ancla externa]
 I --> S[Backup SQL / WAL hasta punto T]
 A --> Y[Copias cifradas verificadas]
 B --> Y
 S --> Q[Candidato aislado]
 Y --> Q
 K --> R
 R --> Q
```

La arquitectura combina garantías distintas:

| Control | Garantía que se verifica | Qué no garantiza |
|---|---|---|
| AES-GCM | Autenticidad y confidencialidad del ciphertext con su AAD | Disponibilidad de la clave o de la copia |
| SHA-256 anclado a lote | Igualdad con bytes confirmados | Identidad de quien administró el bucket |
| VersionId | Identidad de una versión concreta reportada por S3 | Ausencia de nuevas versiones bajo ese nombre |
| COMPLIANCE | Protección temporal de versión | Protección física de disco, cuenta o servidor |
| Recibo HMAC + ancla externa | Detectar cambios respecto de la observación previamente custodiada | Firma de S3, no repudio o actualidad sin custodio |
| PostgreSQL WAL | Reconstrucción del estado transaccional hasta punto nombrado | Restauración automática de sistemas externos |
| Backups de claves | Capacidad futura de descifrado | Revocación retroactiva si una clave fue robada |

No cambiar el HMAC de auditoría junto con las claves de archivo: introduciría una segunda migración de cadenas de integridad; ese problema requiere un protocolo de reanclaje diferente. En este laboratorio la rotación cubre **claves de cifrado de lotes históricos**, no todas las claves del SaaS ni las credenciales de S3.

## 3. Criptografía versionada

### 3.1. Formato anterior y nuevo

El archivo original `history.key` representa generación 0. Los blobs anteriores conservan formato `LAB32V1 || nonce(12) || ciphertext+tag(16)`. No se les agrega encabezado ni se cambia su hash.

Para generación 1 y siguientes:

```text
7 bytes   4 bytes           12 bytes    n bytes + 16
LAB32V2 | entero BE 32-bit | nonce    | ciphertext + tag
```

El AAD es la codificación JSON canónica de un dominio versionado, propósito (incluye tenant e ID de lote) y generación exacta. Si se cambia el ID de generación en la cabecera, el descifrado no debe autenticar; si falta la generación, no se intenta otra clave. La longitud, el digest de ciphertext, los registros y sus MAC, el orden, el ID de lote y los localizadores SQL siguen comprobándose. La clave de generación nunca se envía por HTTP ni se incluye en la tabla.

El código usa AESGCM de cryptography con nonce aleatorio de 96 bits. El tamaño del nonce no es la longitud de la clave (256 bits). El límite de 16 generaciones es deliberado para acotar memoria, inventario, pruebas y operaciones. No equivale a un criptoperíodo universal. La rotación no remedia registros anteriores ya descifrados por un atacante; ante compromiso real, activar procedimiento de incidente, revisar obligaciones, restringir permisos y evaluar mitigación por nueva copia bajo nueva clave sin violar retención.

### 3.2. Compromiso persistente y archivos de creación exclusiva

Cada sucesor `history.keys.01.json` … `history.keys.16.json` contiene sólo generación, huella de la secuencia anterior y nueva clave aleatoria de 32 bytes en hex. Los archivos son privados, canónicos, estrictamente consecutivos, no se sobrescriben; se valida que las claves no se repitan. El compromiso de secuencia es SHA-256 de un dominio y la lista **ordenada** de SHA-256 de claves aleatorias de alta entropía. El compromiso no permite descifrar. No usar este esquema para contraseñas de baja entropía.

La tabla optativa `history_crypto(id=1,generation,anchor)` contiene sólo el compromiso y generación esperados. SQLite exige igualdad exacta de archivo y SQL para claim, confirmación, lectura, scrub y respaldo. Los roles PG de ejecución sólo pueden leerla; el administrador de fixture la instala offline. La secuencia de claves es global al fixture, no una clave por tenant: el AAD separa contextos, pero comprometer material de una generación puede afectar a ambos tenants. El servidor SQLite y el usuario del sistema pueden tener acceso de escritura a DB y claves: esto protege ante configuración accidental, software obsoleto y cambios parciales, **no** ante compromiso del UID completo. Para producción se requeriría KMS/HSM o servidor de claves segregado, claves no exportables cuando proceda, políticas y atestación de versión, autenticación de operador, registro independiente y no reutilizar claves en otros dominios.

### 3.3. Secuencia de rotación y fallo cerrado

1. Detener API y ambos workers del laboratorio, confirmar alcance y ejecutar scrub estricto, backup verificado, guardar ancla, ledger y material de claves separado. No continuar si un objeto es ilegible o no está bajo retención.
2. Verificar generación actual esperada y compromiso SQL; crear el siguiente archivo con `O_EXCL` y fsync de archivo y directorio.
3. Actualizar SQL mediante CAS de la generación/ancla previa (SQLite). PostgreSQL: extensión de fixture de instalación inicial y rol administrador, sin permiso de cambio a runtime. No hay CLI genérico de rotación PG.
4. Reiniciar procesos con el conjunto completo. Observar nueva generación; consultar registros antiguos y nuevos. Scrub de ambos tenants.
5. Custodiar por separado copia de los archivos y anclas de esa generación. Restauraciones de snapshots viejos necesitan su conjunto **exacto** de claves, incluido legado; aislar snapshots y claves históricas, no usar un conjunto viejo contra el origen actual.
6. Verificar que los respaldos nuevos puedan descifrar toda la evidencia referenciada, sin modificar objetos y sin copiar las llaves al candidato.

Si el proceso cae entre escritura de archivo y commit DB, queda una generación futura staging. El runtime no arranca una rotación implícita, no lee ni confirma con esa generación, y el operador puede usar `resume` sólo para el sucesor inmediato cuya cadena coincide con el compromiso SQL previo. No borrar archivos para "arreglar" discrepancias. Un worker de generación anterior puede haber publicado ciphertext de un lote pendiente justo antes de una transición no coordinada: no confirma SQL si la generación cambió; el nuevo worker puede recuperar el ganador y verificarlo gracias a la clave antigua. El procedimiento offline evita que el proceso viejo continúe publicando con una clave retirada de escritura.

**No se destruyen claves ni se implementa su renovación automática.** Retirada de escritura no significa revocación de lectura. Registrar inventario de backups y objetos referenciados, retención efectiva, litigios y autorizaciones antes de cualquier futura destrucción.

## 4. Recibos de custodia y salud

### 4.1. Observación individual

`S3Store.observe` lee un objeto (o pide una versión concreta con VersionId), exige un identificador no nulo, consulta retención de esa versión, exige COMPLIANCE vigente, limita tamaño y valida lectura. No usa una respuesta HEAD aislada ni el ETag como hash criptográfico. La observación registra VersionId, tamaño, SHA-256, fecha de retención. El verificador compara con el digest SQL confirmado, descifra, verifica MAC originales y localizadores. No se devuelven VersionIds a la interfaz.

El recibo por tenant contiene todos los lotes comprometidos observados, ambos recibos, generación del ciphertext, conteos y sello HMAC de dominio separado usando la clave de auditoría. La huella SHA-256 del recibo se custodia fuera del archivo por operador independiente. Si se reutiliza un ancla vieja, el HMAC no prueba actualidad. El recibo se emite **después** de la primera observación completa; no identifica una versión anterior desconocida desde el instante de commit. En un sistema real hace falta registrar el recibo de cada réplica durante el commit de SQL y un log externo de transparencia, además de retención renovada y sincronización del reloj.

### 4.2. Detección de sombreado y ampliación de retención

Un PUT autorizado del administrador puede crear otra versión bajo el mismo nombre. Incluso bytes idénticos tienen un VersionId diferente. El recibo nuevo local puede ser válido criptográficamente y aún así representar un cambio de custodia. Por ello `compare` exige mismo binding y tenant, orden temporal, todos los lotes previos presentes, generación, digest, tamaño y VersionId idénticos por réplica; una retención ampliada se admite. No se admite versión nueva, retención reducida ni desaparición. Prueba nativa: crea intencionalmente una versión nueva de bytes iguales sólo en fixture, obtiene la antigua mediante VersionId y demuestra que la comparación falla. No repara automáticamente.

### 4.3. Estados y límites

| Estado | Interpretación |
|---|---|
| EMPTY | No hay lotes confirmados; no es prueba de disponibilidad S3 |
| OBSERVED | Muestra leída y verificada, sin incidencia observada |
| EXPIRING | Alguna retención observada vence en 6 horas o menos (mínimo válido 60 segundos) |
| DEGRADED | Algún transporte no disponible, pero al menos una copia válida por lote inspeccionado |
| HOLD | Ausencia, corrupción, fallo de permisos/retención, o ningún ejemplar legible de un lote |

Las fechas se miden con reloj UTC real en la observación S3; la antigüedad del evento del fixture puede usar reloj lógico. El código conserva el límite de retención de v2.3 (máximo 8 días admitidos en aula), incluso en lectura. No hay una tarea de renovación; un operador debe controlar la expiración y no modificar WORM de forma unilateral.

El panel de la UI comprueba hasta 4 lotes recientes por tenant sólo a petición del manager. Indica cobertura, conteos y hora de observación, no una certificación de HA, nunca presenta estado de un tenant ajeno. El recibo de operador exige inventario completo hasta 128 lotes por tenant: si supera el límite no produce recibo parcial que se pueda confundir con completo. Un inventario de producción necesitaría paginación sobre snapshot consistente y presupuesto de I/O, freshness, métricas de cola y latencia, alarmas asíncronas con rate limit y workers dedicados.

## 5. Recuperación coordinada física PG17

El backup físico anterior al cambio de generación no incluye los nuevos metadatos del archivo. El WAL sí puede reconstruir esos cambios, pero no incorpora objetos S3 ni llaves privadas. El punto de recuperación T debe incluir a la vez:

- backup base con manifiesto comprobado mediante pg_verifybackup;
- WAL continuo desde el backup hasta T, segmentos completos archivados y digests;
- nombre único de restore point y LSN;
- estado exacto ordenado de SQL, incluyendo history_crypto y history_custody;
- un recibo por tenant (ambos almacenes en cada recibo), copia ciphertext de cada lote referenciado y material de claves externo exacto;
- hash externo del manifiesto cifrado de la prueba.

```mermaid
sequenceDiagram
 participant PG as PostgreSQL origen
 participant S3 as Réplicas S3
 participant C as Custodio
 participant R as Candidato
 PG->>C: Backup base verificado (48 filas, generación 0)
 PG->>PG: Instalar generación 1
 PG->>S3: Publicar 6 eventos nuevos y confirmar (54)
 S3->>C: VersionId + copias exactas
 PG->>C: Digest SQL, punto nombrado LSN, WAL
 PG->>S3: 6 filas posteriores (60 en origen)
 C->>R: Base + WAL hasta T
 Note over S3: Ambos procesos S3 apagados
 C->>R: Copias cifradas + acceso externo a claves
 R->>R: Comparar 9 tablas y verificar filas/MAC/índice
 Note over R: recovery pause, sin TCP, sin promoción
```

La aceptación prepara un segundo PGDATA dentro del contenedor descartable propio; activa archive_mode sólo en ese origen de prueba, usa pg_basebackup -X stream, pg_verifybackup, copia los segmentos archivados (no copiar el segmento activo), registra digests y usa restore_command sobre directorio separado. Después del backup introduce rotación y seis filas reales de SIEM sintético; al capturar T el índice contiene 54 filas; luego introduce seis filas adicionales y conserva 60 en el origen. Verifica que el candidato recupere 54 y excluya las 6 posteriores, con igualdad exacta de nueve tablas, ciphertext copiados, MAC y localizadores, recovery en pausa y rechazo de escritura. No se promociona. El candidato sólo escucha socket Unix privado con permisos restrictivos; no TCP. El entorno de prueba usa tiempo lógico para la poda, no para medir tiempos de recuperación.

**Límites deliberados:** el backup base y WAL se conservan privados dentro del contenedor del fixture, no se implementa su cifrado de transporte/almacenamiento comercial. El ancla externa de la prueba se conserva en memoria separada y no es un servicio de tercero. El backup lógico coordinado de v2.3 y PITR previo siguen siendo contratos separados. No hay procedimiento de backup físico de servidor empresarial, copias offsite, automatización de WAL hacia S3, cambio de timeline o promoción, ni recuperación de secretos a un KMS. Para operación empresarial, usar un orquestador de backups mantenido y probado; la ventana de retención de archivos, snapshots y objetos debe cubrir todos los puntos recuperables.

## 6. RPO, RTO y métrica de la prueba

RPO es la máxima pérdida de información aceptable medida temporalmente desde último estado recuperable; RTO, el máximo tiempo aceptable para restablecer el servicio. No son sinónimos de frecuencia de backup o tiempo de pg_ctl. El escenario congelado mide número de filas verificadas y tiempo efectivo con `time.monotonic()`. El drill SQLite guarda bundle y candidato de forma exclusiva, utiliza ledger de supresiones autenticado y exacto para el estado del escenario, revoca sesiones y agentes y mantiene RESTORE_PENDING. Si no se contabilizan las escrituras posteriores al checkpoint no se puede afirmar RPO 0 global. La prueba PG excluye deliberadamente seis eventos posteriores: estos son válidos en el origen pero fuera del target elegido, no son un fallo de restauración.

RTO operacional incluye detección, decisión, comunicación, provisión, restauración, validación y autorización de promoción, reconexión, observabilidad, y recuperación de la ingestión. La medida del fixture cubre sólo captura/verificación y recuperación/verificación. No se estima SLA ni RTO real a partir de un contenedor GitHub.

## 7. Catálogo práctico de comandos

Ejecutar únicamente en una instancia sintética autorizada, privada y descartable. Las rutas son ilustrativas, no de un sistema de empresa. Para construir el fixture seguir los requisitos de v2.3 y workflow v2.4.

| Comando | Tipo | Resultado / criterio |
|---|---|---|
| `python -m unittest tests.test_resilience -v` | Local | Pruebas específicas de seguridad y compatibilidad |
| `python -m unittest discover -s tests -q` | Local | Regresión de módulos LAB32 |
| `node --check app/web_static/app.js` | Local | Sintaxis JS |
| `python -m app.history_worker scrub --dir .lab32-custodia --authorized-disposable-linux-vm` | Lectura | Scrub completo en ambas copias; si HOLD detener |
| `python -m app.custody_cli ledger --dir .lab32-custodia --dest .lab32-ledger --authorized-disposable-linux-vm` | Copia privada | Ledger independiente |
| `python -m app.custody_cli backup --dir .lab32-custodia --dest .lab32-prev --authorized-disposable-linux-vm` | Copia privada | Bundle + ancla; custodiar por separado |
| `python -m app.resilience_cli rotate --dir .lab32-custodia --expected 0 --offline-api-and-workers-stopped --authorized-disposable-linux-vm` | Cambio offline | Gen 1 + anchor, exige scrub y CAS; reiniciar |
| `python -m app.resilience_cli resume --dir .lab32-custodia --expected 0 --offline-api-and-workers-stopped --authorized-disposable-linux-vm` | Cambio offline | Sólo sucesor preparado con ancla previa exacta |
| `python -m app.resilience_cli report --dir .lab32-custodia --tenant lab-a --dest .lab32-receipt-a.json --authorized-disposable-linux-vm` | Lectura + archivo privado | Recibo completo y SHA externa |
| `python -m app.resilience_cli compare --dir .lab32-custodia --tenant lab-a --previous .lab32-receipt-a.json --anchor "$ANCHOR_PREVIA" --dest .lab32-receipt-a-next.json --authorized-disposable-linux-vm` | Lectura | Versiones previas exactas, nuevos lotes contabilizados |
| `python -m app.resilience_cli drill --dir .lab32-custodia --dest .lab32-drill --offline-api-and-workers-stopped --authorized-disposable-linux-vm` | Crea fixture privado | Captura y candidato RESTORE_PENDING sin promoción |
| `python -m app.custody_native --resilience --authorized-disposable-linux-vm` | Fixture nativo propio | 48 antiguas + 6 nuevas, corte de ambos S3 y restore |
| `python -m app.custody_native --pg-stage --resilience --authorized-disposable-linux-vm` | Fixture PG nuevo | Base+WAL+objetos, candidato físico pausado |
| `python -m app.history_browser --resilience --authorized-disposable-linux-vm` | Navegador | Chromium HTTPS loopback, discos + metadata de prueba |

Los comandos de cambio requieren confirmación explícita de API/workers detenidos. La confirmación no detecta mágicamente procesos ajenos: el operador es responsable de congelar el fixture. No publicar archivos `history.key`, `history.keys.*.json`, los DSN, las credenciales S3 ni recibos reales. No usar `cat` para visualizar las claves. Guardar anclas en custodia independiente. Los comandos PG subyacentes son ejecutados por el orquestador controlado, no ejecutarlos manualmente sobre una base en servicio.

### Ejercicios de diagnóstico

1. Publicar un lote y conservar su SHA. Rotar dos veces. Comparar el blob anterior y nuevos registros; verificar que los tres formatos se lean y que el archivo antiguo conserve bytes exactos.
2. Simular caída entre publicación y commit SQL. Cambiar generación. Evaluar qué pasa si el worker antiguo intenta confirmar; reintentar con llaves históricas.
3. Crear sólo el archivo sucesor sin cambiar SQL. Consultar disponibilidad, recuperar con resume. Explicar por qué no se debe borrar el archivo para salir de HOLD.
4. En fixture nativo, capturar recibo, crear una nueva versión con mismos bytes usando administrador de laboratorio, recuperar versión original por ID. Explicar por qué un SHA igual no basta.
5. Detener A y B individualmente, probar lectura degradada y scrub. Comparar alarmas ante transporte vs datos ausentes.
6. Estudiar el nombre/LSN de restore point: ¿qué pasaría si falta un segmento WAL? ¿qué pasaría si existe WAL pero no un ciphertext referenciado, o si se pierde la clave gen 1?
7. Definir objetivos RPO/RTO propios, diseñar una simulación con observador independiente y repetir en diferentes máquinas; calcular percentiles de duración sólo a partir de mediciones repetidas.

## Evidencia de aceptación

[CI final](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52200724206), revisión de código `1f462524376da618a287e34c696c40ed340529c4`: cuatro jobs PASS. Regresión 348/348; Chromium real 151.0.7922.34, panel funcional (discos y metadata sintética de contrato visual), móvil sin desborde, 0 errores JS y 0 solicitudes externas. S3 real más SQLite: 54 filas mixtas, backup 0,320287 s, restore validado 0,213151 s, ambos S3 apagados. S3 real más PostgreSQL 17: 54 filas de target exactas, tres segmentos WAL, nueve tablas, cuatro objetos, seis eventos posteriores excluidos, recovery pausado; captura inventario/WAL 5,018016 s y restore validado 2,275183 s. Origen 60 filas. Ambos ensayos detectan sombreado con idénticos bytes y recuperan la versión de referencia por VersionId. No se mide RPO/RTO de servicio. Local: 348 pruebas en 99,457 s; CLI rotate/drill comprobada con seis filas mixtas y cuarentena. Primera CI rechazó un desbordamiento móvil, corregido antes de publicar y revalidado. Véase [registro de pruebas](../registro-pruebas.md).

## 8. Referencias primarias y siguientes pasos

Consultadas el 27-12-2026 hora de Chile: [PG17 recuperación continua/PITR](https://www.postgresql.org/docs/17/continuous-archiving.html), [pg_create_restore_point](https://www.postgresql.org/docs/17/functions-admin.html), [pg_verifybackup](https://www.postgresql.org/docs/17/app-pgverifybackup.html), [parámetros de recuperación WAL](https://www.postgresql.org/docs/17/runtime-config-wal.html), [Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html), [NIST SP 800-57 Part 1 Rev. 5](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final), [cryptography AESGCM](https://cryptography.io/en/latest/hazmat/primitives/aead/). No se presume conformidad normativa ni equivalencia entre MinIO histórico y cualquier proveedor S3.

Roadmap: gestor externo KMS/HSM y autorización dual; política criptoperíodo/rotación configurable; credenciales de máquina renovables; recibos persistentes en el commit con selección por VersionId en todas las consultas; feed de alertas asíncronas y exportador con métricas de antigüedad; backup WAL cifrado offsite verificado con catálogo de puntos recuperables; ensayo de dos hosts y redes independientes, restauración aislada con mediciones repetidas y aprobación explícita antes de promoción. Gate HOLD.
