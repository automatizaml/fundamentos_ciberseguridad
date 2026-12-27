# LAB32 v2.1 · Ingeniería de evidencia a gran escala

**27-12-2026 · Cinco jobs CI PASS en aceptación final; producción HOLD.** Almacenamiento histórico, ensayo de capacidad de un millón de filas, recuperación física PG aislada e inventario de release. Complementa [v2.0](18-siem-v2.0-rendimiento-resiliencia.md). Los experimentos usan datos sintéticos exclusivamente en VM propias descartables. No modifica esquemas SQLite 8/PG 9, contratos de ingestión, cuotas ni política actual de poda. Gate de producción HOLD.

## Objetivos y prerrequisitos

Al terminar debes poder:

1. Diferenciar retención operacional, conservación histórica, backup y recuperación física de clúster.
2. Explicar por qué las particiones de PostgreSQL no reemplazan una política de almacenamiento por niveles.
3. Interpretar el manifiesto anclado, segmentos comprimidos y cifrados, HMAC originales y alcance de cada verificación.
4. Copiar evidencia desde el SIEM real hacia un archivo histórico, verificar igualdad exacta y consultar rangos acotados.
5. Medir almacenamiento para 2.000, 100.000 y 1.000.000 de filas experimentales sin elevar las cuotas del SIEM.
6. Distinguir base backup, continuidad WAL y punto de restauración; reconstruir candidato sin promoverlo.
7. Interpretar CycloneDX parcial, vulnerabilidades conocidas y condición HOLD ante ausencia de evidencia.

Prerrequisitos: [transacciones](../20-transacciones-y-concurrencia.md), [RLS](../21-postgres-rls.md), [modelo de cola](../27-colas-tareas-idempotencia.md), [backup](../33-diseno-backup.md), [RTO/RPO](../35-bia-rto-rpo.md), [manifiesto](../39-manifiesto-y-firma-release.md) y [staging](17-siem-v1.9-staging.md). Python 3.12, Linux sin root, ambiente aislado, dependencias autorizadas. Docker local necesario solo para experimentos nativos PG. No ejecutar en producción ni runners self-hosted compartidos.

## 1. El problema que aparece después de la ingestión

Que un SIEM acepte una gran cantidad de eventos no significa que pueda mantenerlos económica y confiablemente durante meses. Una tabla activa con índices de tiempo, tenant y activo puede ser excelente para consultas recientes, pero mantener todas las filas en ese mismo soporte obliga a extender índices, checkpoints, autovacuum, copias de seguridad y restauraciones. Un sistema robusto conserva la posibilidad de consultar evidencia histórica sin hacer que la carga analítica impida recibir eventos del minuto actual.

| Plano | Función | Control de integridad | Estado |
|---|---|---|---|
| Hot | ACK, cola, índice, correlación y casos | autenticación, transacción, HMAC, tenant y RLS | motor anterior sin cambio |
| Warm | archivo segmentado y consulta selectiva | AES-GCM, inventario SHA-256 anclado, HMAC original | biblioteca y fixture |
| Cold | copia íntegra del ciphertext hacia otro destino | relectura, verificación de manifiesto y filas | copia lógica local, no objeto remoto |
| Backup físico | restablece páginas y WAL del clúster | manifest/checksum, WAL continuo y target | ensayo PG separado |
| Custodia | protege claves/ancla, política y accesos | custodia externa y separación de deberes | contrato de diseño, operación pendiente |

Un archivo histórico es una colección de evidencia; no reconstruye usuarios, permisos, transacciones de negocio o todas las páginas PG. Un backup físico recupera estado del clúster; no es una base de auditoría de acceso permanente. Cold no significa inmutable: dos directorios del mismo disco comparten una falla física. Un bucket con Object Lock o medio independiente sería otra implementación; no se simula su garantía mediante una etiqueta. Las credenciales de máquina, cookies, sesiones y datos de documentos no se exportan.

~~~mermaid
flowchart LR
  A[Agentes sintéticos] --> I[Cola e índice hot]
  I --> S[SOC operacional]
  I -->|Snapshot consistente sin borrar| W[Warm: segmentos AES-GCM]
  W --> Q[Consulta acotada por cursor]
  W -->|Copia verificada de ciphertext| C[Cold en ruta nueva]
  W -. digest .-> T[Ancla bajo custodia externa]
  C -. relectura .-> T
  PG[(Clúster PG)] --> B[Base backup]
  PG --> WAL[WAL archivado]
  B --> R[Candidato PITR en cuarentena]
  WAL --> R
~~~

### 1.1 Política futura de ciclo de vida

Ejemplo de política, **no configuración aplicada**: 7 días hot para incidentes recientes, 90 días warm para investigación histórica, cold por período exigido por caso de negocio, con excepción por legal hold y eliminación gobernada. Definir responsable, razón de tratamiento, clase de información, período, prueba de supresión, réplica de anclas y reconstrucción. No imponer ese ejemplo a Firmatraza, Deepquery o nómina: sus categorías y obligaciones son diferentes.

El error crítico sería exportar por tarea cron sin coordinar la poda. En el motor actual una poda por edad o cuota puede quitar filas antes de que el exportador lea; el snapshot v2.1 **no garantiza cobertura histórica continua** y deja intacto ese comportamiento heredado. La futura fase requiere outbox durable, cursor de archivado, estado pendiente/confirmado, idempotencia por rango, confirmación externa dentro del protocolo de retención, pruebas de caída entre escritura de copia y commit, reconciliación y legal hold. Mientras no exista, no afirmar que todos los eventos alguna vez recibidos están archivados. Nunca eliminar hot por haber recibido un ACK, por presencia de un archivo enc o por ver una gráfica verde.

## 2. El formato histórico LAB32 v1

Código: [archive_tiers.py](../app/archive_tiers.py). Preserva todas las columnas originales de la fila SIEM, más tenant, modo y tag; no se sustituye HMAC original por una etiqueta nueva. Se aceptan exclusivamente eventos sintéticos, dos tenants ficticios y catálogo cerrado. El snapshot del motor está limitado por las mismas 2.000 filas por tenant; el benchmark de archivo independiente permite hasta 500.000 filas por tenant/archivo. No hay parámetro para generar tráfico de red o elevar cuotas de API.

### 2.1 Segmentos, catálogo y ancla

Se agrupan hasta 1.000 filas por segmento. JSON canónico conserva orden de filas, tipo entero y claves conocidas. Se verifican identificadores UUID de activo/generación, límites de secuencias, correspondencia fuente/categoría/severidad con catálogo y HMAC de cada evento. El último liga material al tenant y dominio original de evidencia. El event_no es estrictamente creciente. Puede haber huecos por retención anterior: no se inventan ni rellenan. No confundir cursor máximo de tenant con número de registros existentes.

Secuencia de escritura:

1. Aceptar únicamente destino nuevo modo 0700, claves distintas y dimensión acotada.
2. Validar cada fila con clave audit. Si una sola no coincide, no escribir manifiesto final.
3. Convertir a JSON canónico y comprimir zlib nivel 6.
4. Sellar usando AES-GCM con clave dedicada, nonce aleatorio de 96 bits y AAD contextual: lab32/tier/v1, tenant, id aleatorio del archivo y nombre fijo del segmento.
5. Guardar fichero 0600 con apertura exclusiva, sin seguir enlaces simbólicos, fsync.
6. Registrar descriptor: índice, primer y último cursor, número de filas, tiempos mínimo/máximo de recepción, tamaño canónico, tamaño del ciphertext y SHA-256 del ciphertext.
7. Escribir y sincronizar manifiesto cifrado **al final**, después de fsync de directorio para segmentos. Devolver SHA-256 del manifiesto, tenant, scope e identificador como ancla.

La clave de archivo no equivale a clave audit. Una sola clave para documentos, respaldo, archivo y autenticación amplía superficie de compromiso. Nonce aleatorio en cada sellado; no reutilizar nonce bajo la misma clave. AAD no se cifra pero autentica el contexto e impide trasladar ciphertext válido a otro nombre o tenant. Descifrado no dice quién capturó un evento; HMAC no es firma asimétrica ni tiempo externo.

JSON canónico facilita igualdad byte a byte y parsing estricto, sin ambigüedad de claves duplicadas. No se aceptan payloads originales, texto libre, IP, tokens, consultas SQL, rutas de origen ni atributos fuera del esquema.

### 2.2 Ancla, antifraude y límites de confianza

El manifiesto autentica qué segmentos constituyen el conjunto. Colección de archivos cifrados sin manifiesto confiable admitiría eliminación silenciosa de un segmento completo. Incluso con manifiesto válido, un atacante que sustituya el conjunto entero por uno anterior produciría rollback. El lector exige **ancla esperada** de custodia independiente: no calcula el SHA del fichero encontrado para aceptarlo como si fuera esperado. En el ensayo ancla y claves viven en memoria. Custodia, versionado externo, firma operativa y recuperación de claves aún son tareas de despliegue.

| Amenaza | Control |
|---|---|
| Bit alterado en ciphertext | SHA del descriptor + AES-GCM |
| Trasplante de segmento | AAD contextual + descriptor y ancla |
| Segmento eliminado o extra | Inventario exacto en scrub completo |
| Manifiesto reemplazado | SHA esperado desde ancla + AES-GCM |
| Fila falsa o alterada | HMAC original y esquema cerrado |
| Tenant diferente | Contexto tenant y HMAC; PG también RLS nativa |
| Bomba de compresión | Cota antes/después de zlib, rechazo de trailing data |
| Symlink/hardlink/FIFO/archivo público | Directorio privado, dirfd, NOFOLLOW/NONBLOCK, stat fichero regular, dueño y modo |
| Falla antes de cerrar | Sin manifiesto ni ancla válidos; conserva origen |

Sincronizar archivos y directorio mejora durabilidad pero no prueba semántica de almacenamiento remoto, controladora defectuosa o pérdida de host. Tampoco evita administrador local con acceso a llaves y posibilidad de alterar ancla. No es WORM ni certificación forense.

## 3. Consulta histórica, selectividad y prueba de integridad

Scrub completo lee todos los segmentos, valida inventario, SHA-256, descifra/descomprime y comprueba metadatos y cada MAC. Rango selectivo lee manifiesto pequeño y sólo segmentos cuyo primer/último cursor intersectan el rango. Máximo 16 candidatos y 50 resultados por llamada. Respuesta incluye segmentos leídos y next_first si quedan más. No usar offset creciente de millones de filas ni endpoint SQL arbitrario. El manifiesto actual se recorre linealmente (hasta 500 descriptores por archivo); para cientos de miles de segmentos diseñar catálogo transaccional jerárquico, índice por tiempo/tenant y paginación. El catálogo debe tener oráculo de integridad y detectar eliminación.

**Consulta selectiva no certifica segmentos no leídos**: un test altera segmento 2, permite consulta al 1, rechaza el 2 y scrub global. Diferencia entre autenticidad de resultado y completitud del conjunto.

### 3.1 Snapshot real desde hot

[archive_acceptance.py](../app/archive_acceptance.py) utiliza servicios y worker ya probados para crear eventos del fixture. Snapshot abre transacción SQLite de lectura o PostgreSQL REPEATABLE READ READ ONLY. Después del RLS binding realiza recuento, cursor y consulta ordenada con límite. Captura filas visibles en misma instantánea; no lee fuera de tenant ni texto original; no toma locks de escritura. Mantiene la transacción abierta durante exportación acotada y falla fuera de cuota. No mantener transacciones de millones de filas sobre hot DB: en PG una transacción larga retiene versiones MVCC y afecta mantenimiento.

El ensayo comprueba igualdad fila por fila entre 24 filas por tenant de hot, warm y cold. Compara lista completa antes/después y rechazo de usar ancla de otra organización. No permite importar archivo a hot ni reactivar casos/credenciales sin capa de cuarentena y reglas futuras.

## 4. Ensayo de un millón: distinguir archivo de ingestión

El [generador](../app/archive_bench.py) produce eventos sintéticos con misma forma y HMAC, en dos archivos y 24 activos ficticios por tenant. No ejecuta protocolo de agentes, detección o HTTP ni escribe millón de filas en hot. Aísla costo de generador, serialización, compresión, cifrado, fsync, manifiesto, descifrado, HMAC y consulta. Cronómetros monotónicos. RSS es pico del proceso completo Linux en KiB, no RAM de despliegue o consumo kernel.

### 4.1 Resultados locales medidos

Python 3.12.16, cryptography 50.0.0, Linux sin root, filesystem workspace. Cada perfil usa carpeta temporal privada nueva y elimina únicamente su fixture al salir. Claves efímeras independientes. Una corrida por perfil, no estadística de N repeticiones. Entrada repetitiva y normalizada tiene compresibilidad favorable; datos reales pueden comportarse distinto.

| Medida | Smoke | Medium | Million |
|---|---:|---:|---:|
| Filas verificadas | 2.000 | 100.000 | 1.000.000 |
| Segmentos | 2 | 100 | 1.000 |
| JSON canónico (bytes) | 848.360 | 42.774.720 | 429.745.670 |
| Segmentos comprimidos/cifrados (bytes) | 111.986 | 5.594.020 | 55.910.415 |
| Manifiestos cifrados (bytes) | 784 | 21.612 | 215.720 |
| Razón tamaños segmentos | 7,576 | 7,647 | 7,686 |
| Generación y escritura (s) | 0,0501 | 2,2060 | 21,7582 |
| Scrub todos HMAC (s) | 0,0338 | 1,6084 | 15,9365 |
| Filas/s escritura | 39.927,49 | 45.330,64 | 45.959,77 |
| Filas/s scrub | 59.255,58 | 62.173,56 | 62.748,94 |
| Tiempo total (s) | 0,2451 | 7,1879 | 37,8434 |
| RSS máximo (KiB) | 37.068 | 37.288 | 38.164 |
| Copia cold verificada (filas) | 2.000 | 100.000 | no ejecutada |
| Seis consultas: max segmentos leídos | 1 | 2 | 2 |

Million: segmentos + manifiestos ocupan 56.126.135 bytes; razón excluye manifiestos y bloques de filesystem. Reducción de bytes de segmentos ~87%. Seis rangos de consulta (primeras, medias y últimas filas por tenant) se comparan con cursor esperado; seis consultas no estiman p95 estadísticamente. No datos de terceros ni medición de Internet, escritura masiva PG, detección/notificación. En million no se copia todo dos veces; cold se midió medium. No prometer EPS productivos o costo fijo.

### 4.2 Capacidad y presupuesto de disco

Millón de filas de fixture ~56,13 MB, promedio ~56 B/fila con manifiestos. No usar directamente en contrato: formato cerrado repetitivo. Hipótesis conservadora: 50 EPS × 86.400 s × 30 días = 129.600.000 eventos. Si una medición real posterior estima 180 B/fila archivada incluida sobrecarga, 23,328 GB decimales warm/mes. Con cold independiente duplicado, 46,656 GB antes de réplica, WAL, base backup, filesystem, hold y margen. Si los datos reales triplican costo, presupuesto también. Medir distribución de tamaños, cardinalidad tenant, retención, latencia de consulta, IOPS y cuota.

No eliminar campos de evidencia para alcanzar ratio. Comprimir antes de cifrar: ciphertext es poco compresible. No exponer mediciones de tamaño para inferir secretos mezclados con contenido elegido por adversario. Fixture no contiene secretos de eventos, pero tamaño y tiempo pueden filtrar metadatos en sistema real.

## 5. PostgreSQL: WAL, copia física y PITR

Copia lógica exporta objetos lógicos/filas. Copia física toma páginas y archivos compatibles con versión. WAL (write-ahead log) registra cambios para recuperación antes de reflejarlos en páginas persistidas. Un base backup + secuencia íntegra de WAL archivado permite recuperar estado hasta punto concreto. No concede HA: recuperar candidato y promover son acciones distintas. Gap WAL, timeline incorrecta, falta de llaves, backup corrupto o falta de espacio deben provocar HOLD, no anunciar restauración correcta.

[Script PITR](../scripts/pitr-fixture.sh): postgres:17, usuario postgres no root, red none, raíz de contenedor sólo lectura y tmpfs 1 GiB. No acepta paths, DSN ni nombres de clúster externos. Autenticación trust solo socket Unix en directorio 0700 del contenedor descartable; no publica TCP. No usar trust en producción. No toca clúster anterior ni inicia réplica en red SIEM.

El ejercicio crea tabla ficticia con 1.000 filas; pg_basebackup con WAL streaming, fast checkpoint y SHA256 de manifiesto; pg_verifybackup. Inserta 100 filas comprometidas adicionales, calcula SHA-256 de filas ordenadas y crea named restore point lab32_good. Añade 99 filas posteriores, completa segmento WAL y espera copia en archivo local. Se para origen. Candidato separado con restore_command, recovery_target_name y recovery_target_action=pause, sin promoción. Oráculo: recuperación suspendida, 1.100 filas exactas, ausencia de 99 posteriores, SHA completo idéntico y rechazo de escritura. No basta count: podrían existir filas reemplazadas. No autentica fuente productiva.

Checkpoint fast reduce tiempo de ejercicio; fuerza I/O y no es política para clúster ocupado. pg_verifybackup valida backup y WAL requerido por ese backup, no cada WAL futuro. Servidor restaurado en pausa admite lecturas; promoción deliberadamente excluida. No exponer antes de reconciliar revocaciones, sesiones/credenciales y supresiones. Sin backup de catálogo LAB32 completo, WAL cifrado externo, pérdida de disco o failover, no declarar RPO/RTO ni HA. Cronómetro va desde inicio de recuperación hasta candidato validado (resolución milisegundos en el segundo ensayo); no incluye detección, transferencia de backup, aprovisionamiento ni decisión de negocio.

## 6. Cadena de suministro: saber qué se ejecuta

Manifiesto previo omitía JS, CSS, HTML, CJS, scripts shell y Compose staging/policy. [supply.py](../app/supply.py) amplía inventario determinista con esos recursos además de Python/SQL/YAML/JSON/config. SHA-256 detecta cambios respecto de ejemplar esperado, no es firma ni atestación. No incluye .lab32, bases, claves o resultados. Alcance módulo, no todos workflows externos y OS.

[release_inventory.py](../app/release_inventory.py) enumera distribuciones Python realmente instaladas en venv sin system-site-packages, normaliza nombre, conserva versión, produce PURL y formato CycloneDX 1.6. **Inventario parcial de componentes**: no grafo de relaciones, dependencias nativas, paquetes OS, imagen base, metadata build, hashes de wheels o provenance. Componente listado no implica uso de ruta vulnerable. Ausencia de CVE conocida tampoco demuestra seguridad.

Workflow separa venv de pip-audit, umask 077, consulta advisories de distribuciones instaladas (puede divulgar nombres/versiones públicos al servicio), compara cobertura inventario/salida JSON. Cualquier vulnerabilidad, distribución omitida/skip, divergencia o error produce HOLD; nunca --fix ni CVE ignorada silenciosamente. No automatiza actualización que altere contratos del motor. No sube informe con rutas/detalles no revisados. Resultado limpio es puntual, no aprobación. Servicio indisponible mantiene HOLD.

### 6.1 Hallazgo, diagnóstico y remediación real

En las dos primeras ejecuciones pip-audit 2.10.1 localizó doce entradas de aviso en un solo paquete; segundo reporte identificó seis IDs PYSEC distintos repetidos dos veces. Componente: pip 24.0, instalado originalmente con ensurepip al crear venv en Ubuntu. Los avisos indicaron versiones corregidas entre 25.3 y 26.2. No se ocultó ni excluyó pip del inventario. Se corrigió la agregación para conservar los IDs únicos y número bruto de entradas y unir versiones corregidas reportadas, sin confundir duplicados con doce vulnerabilidades independientes. No se reproduce detalle de explotación ni se interpreta un aviso como incidente ocurrido.

Remediación explícita: [requirements-tooling.txt](../requirements-tooling.txt) fija pip 26.3.1, wheel universal y hash SHA-256 tomado de la publicación de PyPI del 10-12-2026. La instalación usa --require-hashes y --only-binary=:all: antes de resolver dependencias de aplicación, en venv de CI, scanner, instalador Ubuntu y Dockerfile. No es --fix automático ni exclusión de un aviso; es un cambio revisable de versión. Se reconstruye la imagen y prueba la versión efectiva e importación, además de reauditar las distribuciones del venv. El bootstrap inicial usa pip provisto por Python para instalar exclusivamente el wheel fijado; riesgo residual de herramienta anterior y confianza en distribución base. No se verificó firma/atestación independiente, ni se fijaron todos los wheels del runtime. [Publicación primaria pip 26.3.1](https://pypi.org/project/pip/26.3.1/).

El número de advisories es una observación del servicio en una fecha, no una propiedad permanente del paquete. El SHA protege contra sustitución de esa descarga respecto del valor confiable obtenido; no garantiza que el código sea seguro.

Siguiente madurez: lock con hashes transitivos, imagen por digest, SBOM de imagen/OS, materiales y firma/atestación de artefacto verificable, comprobación en despliegue, gestión de CVE con responsable/fecha/riesgo, actualización probada y firma release no efímera.

## 7. Prácticas y catálogo reproducible

Dentro de modulos/32-proyecto-integrador en VM propia descartable. No root ni runners compartidos. Cambios solo en fixtures. Revisar runbook 17 para preflight, versiones y puertos. No detener otro proyecto.

### Taller A · Archivo y dimensionamiento

~~~bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --require-hashes --only-binary=:all: -r requirements-tooling.txt
python -m pip install -r requirements-test.txt -r requirements-postgres.txt
python -m app.archive_bench --help
python -m app.archive_bench --profile smoke --authorized-disposable-linux-vm
python -m app.archive_bench --profile medium --authorized-disposable-linux-vm
python -m app.archive_bench --profile million --authorized-disposable-linux-vm
python -m unittest discover -s tests -p test_archive_tiers.py -v
python -m app.archive_acceptance --authorized-disposable-linux-vm
~~~

Entregable: tabla de capacidad/unidad/alcance, compresión, consultas de frontera, memoria, rechazo de archivo alterado. Calcular GB/día para 100 EPS bajo tres hipótesis bytes/fila; aplicar margen 50% y costo copia separada. No extrapolar latencia SIEM. Los archivos de prueba y claves se destruyen al terminar; custodia operativa necesita gestión independiente.

### Taller B · PostgreSQL y aislamiento

Fixture fresco Ubuntu dedicado, puertos loopback de staging libres. Archive consume fixture y lo deja HOLD como performance. No compartir con resilience ni DB anterior.

~~~bash
python -m app.staging preflight
python -m app.staging prepare --authorized-disposable-linux-vm
python -m app.staging bootstrap --authorized-disposable-linux-vm
python -m app.staging archive --authorized-disposable-linux-vm
python -m app.staging status --authorized-disposable-linux-vm
python -m app.staging stop --authorized-disposable-linux-vm
~~~

Entregable: REPEATABLE READ, RLS y snapshot por tenant; validar igualdad y hot sin modificar. No sólo hashes de manifiesto: filas recuperadas y HMAC original. Claves archivo efímeras, no conserva copia inaccesible.

### Taller C · PITR sin exponer clúster

En VM Docker local autorizada, descargar imagen aprobada y contenedor propio descartable. No credenciales ni puertos. No transportar script a servidor existente.

~~~bash
bash -n scripts/pitr-fixture.sh
docker version
docker pull postgres:17
docker run --rm -i --network none --read-only --user postgres --tmpfs /tmp:rw,nosuid,nodev,size=1g,mode=1777 --entrypoint bash postgres:17 -s -- --authorized-disposable-container < scripts/pitr-fixture.sh
~~~

Sin Docker sólo inspección sintaxis. CI verifica backup, WAL, target, exclusión 99 filas, digest exacto y read-only. Analizar named target vs timestamp; en real se registra objetivo con autoridad de cambio y confirma timeline. Si falta WAL, preservar incidente y decidir operador. Sin promoción, no activación servicios.

### Taller D · Inventario y gate

Otra VM/checkout fresco: .lab32-release debe no existir. No borrar release previo para repetir. Dependencias y servicio de advisories autorizados. Scanner separado del runtime.

~~~bash
umask 077
python3 -m venv .venv
.venv/bin/python -m pip install --require-hashes --only-binary=:all: -r requirements-tooling.txt
.venv/bin/python -m pip install -r requirements-app.txt -r requirements-postgres.txt
python3 -m venv .lab32-audit-tool
.lab32-audit-tool/bin/python -m pip install --require-hashes --only-binary=:all: -r requirements-tooling.txt
.lab32-audit-tool/bin/python -m pip install 'pip-audit>=2.9,<3'
.lab32-audit-tool/bin/pip-audit --version
.venv/bin/python -m app.release_inventory inventory
site="$(.venv/bin/python -c 'import sysconfig;print(sysconfig.get_path("purelib"))')"
.lab32-audit-tool/bin/pip-audit --path "$site" --format json --output .lab32-release/audit.json --desc off --aliases off --progress-spinner off --timeout 15
.venv/bin/python -m app.release_inventory audit-summary
python -m unittest discover -s tests -p test_release_inventory.py -v
python -m compileall -q app tests
python -m unittest discover -s tests -q
~~~

Exit 1 puede representar vulnerabilidades, no necesariamente fallo scanner. Analizar gate, findings y cobertura; error red no es cero vulnerabilidades. No publicar inventario/informes privados sin revisar. Workflow maneja status explícitamente; no ignorar gate. No aplicar --fix a ciegas.

## 8. Evaluación y soluciones

1. **¿Por qué no cifrar antes de comprimir?** Ciphertext debería tener alta entropía; compresión no consigue beneficio. Comprimir primero y cifrar con autenticación, limitando expansión al leer.
2. **¿Manifiesto auténtico = archivo auténtico completo?** No hasta verificar inventario y segmentos; establece cuáles deberían existir. Una consulta verifica sólo segmentos leídos.
3. **¿Millón de filas en 37,84 s prueba 26.425 EPS por Internet?** No: experimento offline que incluye escritura y scrub, etiquetas generadas por el propio generador. Ingestión/detección tienen contratos y cuellos distintos.
4. **¿Por qué cursor aunque haya huecos?** Retención parcial no representa filas nuevas. Renumerar destruye referencias; cursor conserva identidad dentro del tenant.
5. **¿Por qué no promover PITR con count correcto?** Comprobar contenido, restaurar revocaciones/supresiones de estado posterior, integridad y aislamiento; promover estado antiguo puede reactivar credenciales.
6. **¿Inventario sin CVE = SBOM completa?** No. Falta OS, imágenes, grafo, dependencias privadas y vulnerabilidades desconocidas; evaluar configuración y código.

Criterio alumno: pruebas positivas/negativas, justificar segmento, rechazo de clave ajena, scopes y custodio, cálculo de espacio con supuesto explícito. Evaluar oráculos y no sólo exit code.

## 9. Evidencia y límites

Regresión local inicial **317 PASS** en 81,028 s; segunda 318 en 80,417 s y final **319 PASS** en 81,932 s (25 nuevas: 17 archivo, ocho inventario/release). Negativas: tenant, clave repetida/incorrecta, HMAC, orden, recuento, manifiesto, segmentos alterados/ausentes/extras, symlink, hardlink, permisos, descompresión acotada, catálogo y rango. Supply: normalización PURL, metadata inválida/duplicada, findings/skips/missing, versión discordante, cobertura web/shell/Compose. Aceptación SQLite hot→warm→cold con 48 filas exactas, hot sin cambio. Evidencia de CI en Ubuntu 24.04:
- [Run 52175700053](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52175700053): regresión 317 PASS (95,482 s), archivo PG 48 filas exactas y RLS, PITR PASS, medium 100.000 cold y million 1.000.000 verificado en 43,5213 s, release HOLD (12 entradas en un paquete).
- [Run 52176531349](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52176531349): diagnóstico acotado confirmó pip 24.0 (seis IDs PYSEC, cada uno duplicado; versiones corregidas reportadas hasta 26.2); PITR 297 ms desde inicio de candidato a oráculo. Las entradas se deduplicaron sin ignorar hallazgos.
- [Run 52176805136](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52176805136): código remediado 8549e5643d2af11fe8876622111086c0f4b44b08. PITR 270 ms, 1.100 filas y digest idéntico; 99 posteriores excluidas, candidato read-only, no promoción. PG archivo 48 filas exactas warm/cold, dos rechazos cross-tenant, RLS, hot intacto. Inventario 23 componentes y manifiesto de 124 archivos, pip-audit 2.10.1: 23/23 examinados, 0 omitidos, 0 hallazgos conocidos (PASS). Imagen Docker nueva: pip 26.3.1, imports de módulos y pip check PASS. El scanner sólo examinó venv, no paquetes OS/imagen, y el manifiesto es del código del commit probado. El cronómetro PITR no es RTO; resolución milisegundos y candidato tmpfs de prueba.
- CI final: **cinco jobs PASS**. Regression 161344656088: 319 pruebas en 108,231 s; SQLite hot/warm/cold exacto; medium 100.000 filas y cold verificado en 10,6627 s; million 1.000.000 filas en 56,5477 s (33,0048 s build; 23,2381 s scrub; 55.913.206 bytes segmentos y 215.720 manifiestos; RSS pico 49.044 KiB). La diferencia frente a ejecución local confirma que no son tiempos garantizados. La fuente validada es el commit citado; la documentación se añade después de la ejecución.
Ver [registro](../registro-pruebas.md) para métricas separadas por entorno.

Gate HOLD: retención coordinada, archivo remoto independiente e inmutabilidad, legal hold, búsqueda histórica API/RBAC, carga prolongada end-to-end, backup físico esquema completo LAB32 y reconciliación, PITR de clúster real, réplica/failover, TLS PG, SBOM/escaneo de imagen, firma release, monitoreo del archivado, custodia y auditoría independiente. No se conectó VPS, sistemas ajenos o datos reales.

## Fuentes primarias

- PostgreSQL 17: [WAL](https://www.postgresql.org/docs/17/wal-intro.html), [archivado continuo y PITR](https://www.postgresql.org/docs/17/continuous-archiving.html), [pg_basebackup](https://www.postgresql.org/docs/17/app-pgbasebackup.html), [pg_verifybackup](https://www.postgresql.org/docs/17/app-pgverifybackup.html).
- Cryptography: [AEAD/AESGCM](https://cryptography.io/en/latest/hazmat/primitives/aead/).
- OWASP CycloneDX: [especificación y guía SBOM](https://cyclonedx.org/specification/overview/).
- PyPA: [pip-audit](https://github.com/pypa/pip-audit), CLI y alcance.
- [Workflow](../../../.github/workflows/lab32-v21.yml). Consultas de referencia 27-12-2026; código original y ejemplos diseñados para el curso.
