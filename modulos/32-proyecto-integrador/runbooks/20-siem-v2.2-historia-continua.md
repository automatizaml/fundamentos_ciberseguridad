# Runbook 20 · SIEM v2.2: historia continua, outbox transaccional, consulta unificada y recuperación

**Alcance:** laboratorio sintético, dos organizaciones ficticias, entorno Linux aislado autorizado. Esta etapa no habilita procesamiento de registros reales, administración remota, retención legal, S3, Object Lock ni operación de producción. No actualices una instancia existente con información real.

## 1. Qué problema resolvemos

El motor SIEM de v1.5 conserva hasta 2.000 eventos por organización y hasta 24 horas. En v2.1 se demostró que una instantánea puede convertirse en archivo cifrado y verificable; sin embargo, si la poda se ejecuta entre dos instantáneas, ninguna de ellas garantiza incluir todas las filas retiradas. Tampoco basta escribir un JSON y luego borrar la tabla: son dos sistemas de persistencia, y una interrupción puede ocurrir en cualquier punto.

v2.2 cambia la semántica de retención cuando un gestor activa una política. El borrado de una fila caliente tiene como efecto inseparable una copia exacta en una tabla de salida persistente, denominada *transactional outbox*. No es una cola en RAM. La confirmación del traslado a archivo es un segundo commit independiente. La poda anterior a la activación sigue siendo irrecuperable si no existe una copia separada.

## 2. Arquitectura y tres estados

```mermaid
flowchart LR
  A[Agente sintético] --> B[Cola SIEM]
  B --> C[Eventos calientes]
  C -->|Misma transacción: copia y poda| D[Outbox histórico]
  D -->|Claim persistente| E[Worker de historia]
  E -->|AES-GCM, fsync, lectura| F[Objetos locales]
  F -->|Verificar y confirmar en DB| G[Índice histórico]
  G -->|Misma transacción| H[Retirar outbox confirmado]
  C --> I[Consulta unificada del gestor]
  D --> I
  G --> I
  I --> F
```

La unidad de identidad sigue siendo la pareja organización/cursor. Los registros conservan activo, generación, secuencia de lote, posición, fuente, código, categoría, severidad, cantidad, relojes de observación/recepción/proceso, procedencia sintética y autenticador original. No se añade texto de logs. El índice guarda sólo localizadores y metadatos mínimos de búsqueda; no pretende sustituir el objeto original.

### Modelo de datos

| Tabla | Función | Invariante |
|---|---|---|
| `history_schema` | versión de extensión independiente | versión 1 |
| `history_policy` | política de cada organización | revisión CAS; cuotas; cursor y poda previa |
| `history_outbox` | evidencia exacta pendiente | identidad única; sólo modo sintético |
| `history_batch` | claim y ancla autenticada | máximo 128 eventos; un pendiente por tenant |
| `history_index` | localizador de evidencia confirmada | identidad única; referencia a lote |

El esquema base permanece SQLite 8 / PostgreSQL 9. La instalación explícita es transaccional en el motor SQL. La clave y el directorio se preparan por separado, por lo que si se interrumpe la instalación puede quedar una preparación parcial. Nunca borres material parcial automáticamente: conserva y revisa. La instalación no equivale a activación.

PostgreSQL aplica RLS forzado a las cuatro tablas con datos de tenant; contexto local de transacción; los roles de aplicación y worker no son el propietario. El worker recibe la clave de auditoría y clave de archivo, no claves de documentos ni credenciales de usuario. La aplicación puede insertar por trigger de poda pero no confirmar lotes ni eliminar outbox; el worker puede confirmar e indexar. SQLite no ofrece esa separación de roles SQL; el usuario del proceso y su directorio privado son la frontera. Ningún rol de aplicación lleva permisos de administración del motor.

## 3. Protocolo exacto

1. **Retención:** `BEFORE DELETE` copia la fila a outbox y actualiza el contador capturado. Un error de cuota, restricción o transacción aborta la poda completa y conserva la evidencia caliente. Si el tick también estaba indexando, su trabajo se revierte. El worker SIEM existente usa savepoint y backoff.
2. **Claim:** bajo transacción y lock de tenant se vuelve a utilizar el lote pendiente, si existe. Si no, se toman hasta 128 filas sin asignar ordenadas por cursor. Se comprueba cada MAC original. El identificador es SHA-256 del JSON canónico de las filas completas. El lote y sus asignaciones se confirman juntos.
3. **Publicación sin lock SQL:** el worker comprime JSON canónico con zlib y lo cifra con AES-GCM, nonce aleatorio y AAD que incluye dominio, tenant e identificador. Una clave de historia independiente de auditoría protege la confidencialidad del objeto. No se escriben archivos con rutas proporcionadas por el usuario. El directorio privado y los archivos regulares exclusivos impiden colisiones accidentales, enlaces simbólicos y acceso ordinario por otros usuarios.
4. **Durabilidad local:** el protocolo usa flock compartido por escritores, un archivo temporal exclusivo, fsync de fichero, renombrado dentro del mismo directorio y fsync de directorio, seguido de lectura de comprobación. Si ya existe un objeto, no se sobrescribe; se relee y comprueba contra la identidad del lote. El hash del ciphertext no es el hash del plaintext.
5. **Confirmación:** vuelve a una transacción de escritura con el tenant. Verifica estado, ancla, asignaciones y contenido; crea los localizadores, sella los metadatos del lote con HMAC, elimina las filas asignadas del outbox y registra una auditoría. Todo ello se confirma o revierte junto. Si otro worker llegó antes, verifica el objeto y los localizadores, y devuelve replay sin otra auditoría ni nuevo índice.
6. **Búsqueda:** sólo manager autenticado. Consulta conjunta de eventos calientes, outbox y localizadores confirmados desde la misma instantánea de lectura; verifica la fila original o el lote cifrado y los localizadores. En PG se usa lectura repeatable read. Pagina por cursor descendente exclusivo; cada página es una nueva instantánea, no se garantiza una fotografía congelada de varias páginas. Campos con nombre cerrado y parámetros SQL ligados.

## 4. Matriz de interrupciones

| Punto de caída | Copia que permanece | Reinicio |
|---|---|---|
| Antes de commit de poda | Caliente | Reintentar tick |
| Después de commit de poda | Outbox sin asignar | Claim |
| Después de claim | Outbox asignado y metadatos | Mismo identificador |
| Antes del renombrado | Outbox; puede quedar temporal | No reutilizar temporal; nuevo intento |
| Después de publicar, antes de confirmar | Outbox más objeto completo | Releer y verificar el mismo objeto |
| Durante confirmación SQL | Outbox o índice confirmado, nunca medio commit | Retomar o replay |
| Después de confirmar | Índice y objeto | Scrub y consulta |
| Objeto ausente o corrupto después de confirmar | Índice sin evidencia legible | HOLD; recuperar copia verificada de custodia independiente |

El protocolo evita pérdida por las interrupciones modeladas de proceso y fallos de escritura detectados. No protege contra pérdida total del disco, modificación por el propietario con ambas claves, rollback de la base a una copia antigua, manipulación maliciosa del motor ni desaparición de objeto después del commit. fsync depende también del contrato del filesystem y almacenamiento. No es WORM: el propietario puede borrar objetos. No confundir *exactly once lógico* con una garantía distribuida universal.

La prueba de proceso usa `os._exit(71)` en un hijo real inmediatamente después de publicar; no ejecuta destructores ni rollback de Python. El siguiente worker encuentra el claim confirmado y el mismo ciphertext byte por byte.

## 5. Política por organización

Activación explícita y CAS (compare-and-swap) mediante número de revisión, protección CSRF del frontend, y el requisito MFA si la política base de administración lo exige. La configuración no cambia de forma retroactiva la historia ni reconstruye registros podados. No se admite una organización con streams o eventos local_vm. Una vez activada, no hay desactivación, reducción de historia existente ni borrado histórico por antigüedad en esta versión.

| Parámetro | Límite |
|---|---:|
| Ventana caliente | 900–86.400 s |
| Eventos calientes | 128–2.000 |
| Pendientes históricos | 4.096 por tenant |
| Historial capturado acumulativo | 100.000 por tenant |
| Tamaño lote | 1–128 filas |
| JSON descomprimido máximo | 1 MiB |
| Resultados de consulta | 1–50 por página |

Cuotas deliberadamente bajas para aula. La presión del outbox produce backpressure: el tick falla sin eliminar filas y la cola de ingestión puede llenarse. No aumenta memoria sin límites ni degrada a borrado silencioso. Al alcanzar 100.000 capturas se requiere diseño de retención de archivo y decisión de custodia; no rebajar el contador a mano. El estado en interfaz muestra *pending*, fecha más antigua, confirmados, número de lotes, conciliación y HOLD de capacidad. Conciliar contadores no sustituye el scrub criptográfico.

Ejercicio de dimensionamiento: si una organización genera 20 eventos/s durante 60 segundos, la cola histórica podría acumular 1.200 filas en caso de poda inmediata y worker histórico parado. Con un límite de 4.096, a esa tasa la reserva teórica es aproximadamente 205 s, sin contar filas ya pendientes. No es garantía de rendimiento: depende de escritura real, del ritmo de poda y confirmación. Con 2 s entre vueltas y 128 filas por tenant por vuelta, la tasa teórica máxima del scheduler es 64 filas/s antes de costes de DB/disco. Medir latencia, backlog y percentiles antes de dimensionar.

## 6. Práctica SQLite

En una VM propia aislada, Linux, usuario no root; instalar los requisitos del runbook 01. Crear **otra** instancia si ya hay evidencia que conservar. No usar sudo para ejecutar la aplicación. La ruta debe ser privada y el usuario dueño.

```bash
umask 077
# Desde este módulo; crear una instancia sintética nueva mediante runbook 01.
python -m app.history_worker initialize --dir .lab32 --authorized-disposable-linux-vm
# Reiniciar API local según runbook 08 (cargará opcionalmente history.key).
# Activar desde Explorador SIEM > Historial continuo con cuenta manager.
python -m app.history_worker once --dir .lab32 --authorized-disposable-linux-vm
python -m app.history_worker continuous --dir .lab32 --authorized-disposable-linux-vm
# En otra terminal; ejecución de solo lectura sobre snapshot.
python -m app.history_worker scrub --dir .lab32 --authorized-disposable-linux-vm
```

El worker de historia no reemplaza al worker SIEM: ambos deben ejecutarse para transferencia autónoma. Un error sale con HOLD y conserva disco y DB; investigar antes de reiniciar. SIGTERM/SIGINT permite detener después de la operación en curso. El CLI no imprime contenidos ni claves. El archivo temporal huérfano no se borra automáticamente. Cada objeto permanece en `history/`, extensión `.enc`; la clave de historia reside en `history.key` (0600), nunca en Git. En este laboratorio el API y worker necesitan lectura de esa clave y almacén para búsqueda y verificación. Separar físicamente roles de filesystem y gestionar claves con servicio externo son trabajos posteriores.

## 7. Práctica PostgreSQL de aceptación

No aplicar SQL a servidor productivo. El orquestador consume un fixture nuevo, usando puerto loopback y roles restringidos del runbook 17. El paso `history` instala la extensión y ejecuta toda la prueba; consume el fixture y acaba HOLD. No es un instalador de PostgreSQL de producción.

```bash
python -m app.staging prepare --authorized-disposable-linux-vm
python -m app.staging bootstrap --authorized-disposable-linux-vm
python -m app.staging history --authorized-disposable-linux-vm
python -m app.staging stop --authorized-disposable-linux-vm
```

La prueba usa ingestión y workers reales, 24 eventos por tenant, poda a outbox, búsqueda pendiente, interrupción después de publicación, reintento, búsqueda exacta y scrub. Comprueba aislamiento SQL sin contexto y contexto de otra organización, además de ausencia de DELETE de outbox/INSERT de lote para el rol API. El archivo `infra/postgres/21-history-v1.sql` debe ejecutarse offline por operador autorizado con exclusión de migraciones/particiones. No ejecutar DROP/TRUNCATE/DETACH de particiones: esos caminos no forman parte del contrato de captura fila por fila.

## 8. API del navegador

| Método y ruta | Contrato |
|---|---|
| GET `/ui/api/siem/history/status` | disponible, activo, política, conciliación y capacidad |
| POST `/ui/api/siem/history/policy` | revisión esperada, segundos calientes y cuota |
| GET `/ui/api/siem/history/events` | fuente, código, activo, límites de recepción Unix, cursor, límite |

Sesión cookie HTTPS del gestor; sin tenant recibido como argumento. La consulta unificada incluye registros calientes incluso si exceden la edad configurada y la poda todavía no se ejecutó. La página histórica presenta procedencia por capa y verificación local, sin mostrar MAC, claves o ciphertext. En un fallo de integridad de un candidato se rechaza la consulta completa, no se retorna evidencia parcial como verificada. El filtro es de metadatos; no es búsqueda de texto libre, SQL arbitrario, lenguaje SPL/KQL, ni correlación retroactiva.

## 9. Backup y recuperación

El backup SQLite tradicional copia sólo base de datos; desde ahora rehúsa un snapshot de política histórica activa. El restaurador tradicional también rehúsa un candidato con historia activa. Un operador no debe tomar el backup del runbook 04 ni un PITR sólo SQL como garantía de recuperación del sistema completo. Para avance futuro: detener escritores; coordinar snapshot de DB y objetos, conservar keyring y clave de historia en custodia separada, exportar ancla externa e inventario de objetos, restaurar a instancia aislada y reconciliar todos los lotes y outbox antes de abrir servicio. Implementar y probar esta operación como contrato posterior. No hay restauración histórica coordinada automática todavía.

Un scrub completo verifica todos los objetos de batches confirmados, el ancla autenticada de cada batch, los localizadores exactos y los MAC de filas pendientes. No valida temporales huérfanos o archivos fuera del índice ni certifica que no se haya eliminado simultáneamente estado y contador por un atacante con acceso completo. Un digest local es evidencia de consistencia frente al estado esperado, no prueba legal o autenticidad del emisor.

## 10. Pruebas y ejercicios guiados

```bash
python -m unittest tests.test_history -v
python -m unittest discover -s tests -q
python -m app.history_acceptance --authorized-disposable-linux-vm
node --check app/web_static/app.js
# Con Playwright y Chromium previamente instalados (CI).
python -m app.history_browser --authorized-disposable-linux-vm
```

1. Ejecutar el test de terminación real y explicar por qué un nuevo nonce AES-GCM en el reintento no implica un segundo objeto. Revisar el hash/id lógico frente a SHA del ciphertext.
2. Ejecutar prueba de concurrencia; reproducir el orden de claims, publicación y confirmación. Verificar un único objeto, un índice y replay.
3. Ejecutar prueba que modifica un byte cifrado; demostrar por qué no se entrega una respuesta parcial ni se sobrescribe el objeto. No modificar evidencia fuera del fixture.
4. Simular cuota agotada con el fixture de test: la modificación controlada del contador no representa 100.000 eventos ingeridos. Verificar que las filas calientes quedan intactas y explicar la necesidad de monitorizar backpressure.
5. Activar policy de ambos tenants de prueba e intentar recuperar eventos ajenos. Verificar denegación de lectores, revisión CAS, CSRF y ausencia de contexto SQL.
6. Buscar el mismo cursor antes de poda, cuando está en outbox y cuando está confirmado. Las capas cambian; la identidad no. Verificar que el filtro temporal se basa en recepción, no observación auto-declarada.
7. Intentar backup tradicional sobre fixture activo: debe rechazar sin producir un archivo declarado válido.

### Resultado observado

- Regresión local completa: 329/329 (10 pruebas nuevas), 86,608 s. La aceptación real SQLite retuvo y verificó las 48 filas exactas.
- PostgreSQL 17 en CI, 48 eventos exactos, 48 capturados, 48 escrutados, interrupción y recuperación tras publicación, RLS y privilegios PASS.
- Chromium 151.0.7922.34 en CI, TLS loopback con CA propia y excepción por SPKI del fixture: activación, 3 pendientes, 3 archivados, filtro de 1 evento, lector restringido, viewport móvil sin desbordamiento, cero errores JS y solicitudes externas.
- El primer fixture de navegador vencía su sesión al adelantar el reloj; renovación de sesión explícita en la revisión corregida. No se cambió el TTL de la aplicación.
- [Evidencia CI de la revisión corregida](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52187184441).

## 11. Roadmap tras v2.2

Prioridad próxima: adaptar el contrato de objeto a almacenamiento independiente con creación condicional, versionado, Object Lock y credenciales mínimas; probar tanto timeout ambiguo de publicación como pérdida del servidor; anclar inventario fuera de DB. Luego: snapshot coordinado y restore con dos copias y PITR, rotación de clave sin perder historia, scrub programado y métricas de backlog/edad/errores, retención y legal hold con autorización independiente, escalabilidad y failover con fencing. Deben existir pruebas de recuperación antes de afirmar durabilidad distribuida o disponibilidad. El gate de producción continúa HOLD.
