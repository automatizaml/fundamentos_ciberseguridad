# Runbook 13 · LAB32 v1.5 — SIEM propio: eventos, cola, correlación, búsqueda y evidencia

> Documento histórico v1.5. El migrador vigente llega a esquema 7, con lectura de exportaciones propias y procedencia; consultar [runbook 14](14-siem-v1.6-recoleccion.md).

**Entorno:** instancia LAB32 local de aula, usuarios y activos ficticios, emisor sintético, HTTPS loopback. No capturar logs de servidores reales, datos personales, IP, identificadores, credenciales ni tráfico. No publicar receptores. No realizar pruebas contra clientes o sistemas productivos. Gate HOLD: un SIEM de aprendizaje funcional en SQLite, no una plataforma empresarial certificada ni un servicio gestionado.

## 1. Del SOC al SIEM

En v1.3 se inscribió un agente con identidad propia y se recibieron señales periódicas de capacidad, disponibilidad y configuración. En v1.4 se añadió un motor de reglas y un ciclo de vida de casos. Un heartbeat explica qué estado informa un activo a una hora, no todos los acontecimientos intermedios. Un evento describe una ocurrencia discreta, por ejemplo una denegación, cambio de configuración o error de servicio. Un log es una representación almacenada de uno o varios eventos. No todo evento es un incidente.

Un SIEM (Security Information and Event Management) integra recepción, normalización, almacenamiento, búsqueda y análisis de eventos. Su valor operativo aparece al combinar observaciones de varias fuentes, reconstruir ventanas temporales y generar casos con referencias. El SOC organiza el trabajo humano: reconocer, investigar, remediar, comprobar y cerrar. El SIEM aporta evidencia, no reemplaza juicio del analista.

NIST SP 800-92 describe la gestión de registros como parte de una infraestructura y procesos organizacionales. Es una referencia de fundamentos, no una receta de implementación. NIST trabaja en una revisión de planificación de log management; consultar su estado antes de utilizarla como guía definitiva. OWASP orienta a elegir atributos útiles, distinguir hora del evento y hora de registro, y evitar material sensible innecesario. LAB32 adopta minimización desde el contrato: no acepta texto de logs ni identificadores personales. Esto también limita qué hipótesis pueden investigarse.

### Objetivos medibles

1. Emitir un lote JSON cerrado con secuencia independiente del heartbeat y autenticación TLS.
2. Confirmar recepción en cola durable antes del procesamiento; probar duplicados, saturación, reloj y reintento.
3. Normalizar entradas simuladas de Linux, Nginx, PostgreSQL, aplicación, Docker y colector.
4. Consultar un índice con filtros, cursor, timestamps y evidencia autenticada.
5. Correlacionar eventos del mismo tenant, activo y generación dentro de ventanas temporales.
6. Integrar resultados con el SOC v1.4, asignar casos y verificar señal antes del cierre.
7. Evaluar retención, exportación, latencias y limitaciones de cobertura.

No hay intentos de autenticación reales, cambios de servicios ni simulaciones de ataque sobre máquinas. Sólo se emiten valores estructurados inventados. No se implementan listeners Syslog, lectores journald, escaneo, EDR, clasificación MITRE, consultas arbitrarias de logs, conectores reales, mensajería externa ni remediación automática.

## 2. Diseño de arquitectura

~~~mermaid
flowchart LR
 A["Agente de eventos Python: fixture"] -->|"HTTPS + credencial Agent"| B["Receptor FastAPI"]
 B --> C["Cola durable SQLite: ACK"]
 D["Gestor o CLI: procesar tanda"] --> C
 C --> E["Normalizador + HMAC"]
 E --> F["Índice de eventos"]
 F --> G["Correlación temporal: 4 reglas"]
 G --> H["Casos SOC y evidencia"]
 F --> I["Explorador SIEM: filtros y detalle"]
 F --> J["Exportación privada HMAC"]
 E --> K["Retención tiempo/cuota"]
 H --> L["Indicadores operativos"]
~~~

El receptor no procesa ni busca casos antes de confirmar recepción: guarda lote pendiente y actualiza secuencia en la misma transacción. El procesador consume máximo ocho lotes por ejecución y realiza indexado, retención y reconciliación bajo lock de tenant, en una transacción distinta. Esto desacopla recepción y tratamiento aunque ambos usan la misma SQLite educativa. No es un broker independiente ni un worker en segundo plano ya instalado.

| Componente | Archivo |
|---|---|
| Catálogo, contrato, parser y correlación pura | app/siem_model.py |
| Cola, índice, autenticación, búsqueda y exportación | app/siem.py |
| Emisor HTTPS sintético | app/agent_events.py |
| Outbox local y ACK | app/agent_client.py (modelos y archivos separados) |
| API web/máquina | app/web.py, app/api.py |
| Integración de casos | app/soc.py, app/assets.py |
| Frontend y estilos | app/web_static/app.js, style.css |
| Operador local | app/cli.py |
| Migración | app/migrations.py |
| PostgreSQL RLS candidato | infra/postgres/11-v6-siem.sql, 12-v6-siem-contract.sql |
| Pruebas | tests/test_siem.py, tests/test_web_loopback.py, tests/browser/smoke_siem.cjs (visual candidato) |

## 3. Preparar y migrar

Para instalación desde cero consultar [runbook 01](01-local.md): Python 3.12 y dependencias revisadas, init local, CA propia, Uvicorn loopback. Instalaciones nuevas inicializan ledger [1,2,3,4,5,6].

Para actualizar v1.4 o anterior, detener aplicación y emisores, identificar las rutas de aula, verificar permisos y generar una copia con nombres nuevos. No ejecutar init de nuevo. Seguir [runbook 04](04-backup-restore.md).

~~~bash
python -m app.cli audit
python -m app.cli backup antes-v6.enc
python -m app.cli ledger antes-v6-ledger.json
python -m app.cli restore antes-v6.enc antes-v6-ledger.json candidato-antes-v6.db
# Comprobar RESTORE_PENDING; no promover el candidato.
python -m app.cli migrate
python -m app.cli migrate
python -m app.cli audit
python -m unittest discover -s tests -v
~~~

La migración desde v5 añade siem_stream, siem_queue, siem_events, siem_stats e índices en una transacción, registra versión 6 y conserva datos previos. Repetir devuelve changed=false. No importa logs, no crea casos retrospectivos durante DDL ni habilita emisor. Ante fallo no borrar la base ni alterar ledger manualmente; preservar copia y revisar.

Para PostgreSQL, [runbook 03](03-postgres.md) aplica SQL 11 después de SQL 09 y contrato 12 con rol runtime. PostgreSQL/Compose/Nginx nativos no ejecutados aquí. No usar sobre producción.

## 4. Taxonomía y normalización

En SIEM real los datos son heterogéneos (Syslog, JSON, journald, logs estructurados), con formatos, fechas, campos opcionales y datos sensibles. Un normalizador convierte representaciones a un esquema común. Su calidad condiciona búsquedas y alertas.

Partimos de un **formato deliberadamente ficticio**, no de un log real:

~~~text
LAB32|1800000000|nginx|nginx_http_5xx|7
~~~

parse_fixture valida prefijo, ASCII, longitud, cinco campos exactos, código/fuente enumerados y cantidad entera 1..100. Devuelve WireEvent, no conserva la línea. Las entradas desconocidas se rechazan; no se guardan como texto libre. El normalizador define categoría y severidad de registro a partir del catálogo del receptor.

| Fuente | Código de aula | Categoría / severidad |
|---|---|---|
| Linux | linux_auth_failure | authentication / warning |
| Linux | linux_auth_success | authentication / info |
| Linux | linux_config_change | change / info |
| Nginx | nginx_http_4xx | http / info |
| Nginx | nginx_http_5xx | availability / warning |
| PostgreSQL | postgres_auth_failure | authentication / warning |
| PostgreSQL | postgres_connection_error | availability / warning |
| Aplicación | application_auth_failure | authentication / warning |
| Aplicación | application_auth_success | authentication / info |
| Aplicación | application_access_denied | authorization / warning |
| Aplicación | application_error | availability / warning |
| Docker | docker_service_stopped | availability / warning |
| Docker | docker_service_started | availability / info |
| Colector | collector_checkpoint | coverage / info |

count expresa cuántas ocurrencias declara el emisor en una fila agregada; no es cantidad de registros indexados. Un registro HTTP 5xx con count=7 es una fila, siete ocurrencias declaradas. Se autentica el origen de la declaración, no su veracidad sobre un equipo. La severidad de caso puede ser crítica aunque sus registros componentes sean warning.

### Identidad y tiempo

- Tenant, asset y generation se resuelven por credencial en el receptor.
- observed es epoch UTC aportado por el emisor.
- received es reloj del receptor al aceptar lote.
- processed es reloj al indexar.
- event_no es contador creciente dentro del tenant.
- batch_seq y offset_no enlazan fila con lote y posición; UNIQUE impide doble indexado.

La interfaz presenta fechas según navegador; cálculos en epoch segundos. No confundir event_no con orden causal global ni observed con tiempo confiable independiente. Una nueva recepción rechaza observed_at a más de 300 s del reloj receptor; un ACK histórico duplicado no vuelve a evaluar hora.

## 5. Recepción y outbox

POST /agent/v1/events usa Authorization de esquema Agent con la identidad de v1.3 y **secuencia independiente** del heartbeat. No acepta cookies, Origin de navegador, Bearer, tenant, texto, paths, URLs, IP, usuarios ni campos adicionales. HTTPS con CA explícita; no sigue redirecciones.

Ejemplo estructurado ficticio (timestamp ilustrativo, no copiar valor fijo en ejecución real):

~~~json
{
  "schema_version": 1,
  "sequence": 1,
  "mode": "synthetic",
  "events": [
    {"source": "linux", "code": "linux_auth_failure", "observed_at": 1800000000, "count": 4},
    {"source": "application", "code": "application_auth_failure", "observed_at": 1800000000, "count": 3},
    {"source": "collector", "code": "collector_checkpoint", "observed_at": 1800000000, "count": 1}
  ]
}
~~~

Contrato: 1..16 registros; count 1..100; máximo un checkpoint por lote, cantidad=1. Cuerpo HTTP máximo 4096 bytes. Proxy candidato aplica cota/rate limit junto con heartbeat. Control por credencial: mínimo 5 s entre tandas nuevas.

Secuencia estricta último + 1. Hash canónico de JSON, lote autenticado HMAC y actualización de siem_stream dentro de transacción. Repetición exacta de última secuencia devuelve ACK original, no agrega fila, no cambia received ni refresca checkpoint. Mismo número con otro contenido o salto produce 409. El ACK (200, sequence, duplicate, received) significa **recibido en cola**, no indexado, correlacionado o archivado.

El emisor reutiliza escritura atómica y lock de agent_client.py con Batch y ruta SIEM fija. Estado privado exclusivo, marca stream=events y fingerprint de dominio separado. No compartir archivo con heartbeat. Persiste la tanda antes del envío; ante pérdida de respuesta reenvía contenido canónico idéntico incluso si se seleccionó otro escenario. ACK válido actualiza last_ack y limpia pendiente. Token desde archivo 0600 y directorio 0700. Rotar credencial reinicia canal de secuencia, no autoriza saltos. No desactivar TLS.

| Respuesta | Interpretación / acción de aula |
|---|---|
| 200 | ACK nuevo o duplicado; avanzar si corresponde a pendiente |
| 401 | Revisar enrolamiento, no reenviar indefinidamente |
| 409 siem_sequence | Conservar estado; verificar una sola instancia |
| 413/422 | Revisar contrato/versión/reloj, no aceptar texto libre |
| 429 siem_rate | Esperar 5 s, no regenerar pendiente |
| 429 siem_queue_full | Procesar cola, conservar pendiente |
| 503 | Cuarentena o integridad; detener e investigar |
| Timeout/TLS | Preservar outbox, repetir exactamente; revisar CA |

Una pendiente no aceptada que envejece puede superar tolerancia temporal. No alterar el estado, regenerar mismo número con otro cuerpo ni saltar. Revisar con operador autorizado y preservar evidencia antes de decidir una rotación. El comando se ejecuta una vez, no inicia reintentos infinitos.

## 6. Práctica guiada

Abrir https://127.0.0.1:9443/ según runbook 01 con CA propia. Entrar como lab-a-manager. Crear vm-siem-fixture en Activos y agentes y guardar credencial una sola vez en directorio privado como [runbook 11](11-activos-agentes-v1.3.md). No pegar token en argumentos, correos o capturas. Usar archivo de estado distinto:

~~~bash
python -m app.agent_events --token-file .lab32-agent/token --state .lab32-agent/events.json --ca .lab32-tls/ca.pem --scenario auth_burst
~~~

Salida esperada primera aceptación: QUEUED 1 duplicate=False. El escenario auth_burst sólo inventa cuatro fallos Linux, tres de aplicación, dos PostgreSQL y checkpoint. No realiza intentos de acceso. Cuatro registros, nueve ocurrencias declaradas. Abrir Explorador SIEM y actualizar: una tanda pendiente, sin indexado nuevo. Pulsar Procesar cola: cuatro filas y dos casos (ráfaga y múltiples fuentes). En Centro SOC revisar prioridad y referencias de primera evidencia.

--edge sólo selecciona HTTPS loopback 8443 si se valida proxy de aula. Default 9443. No existe host arbitrario.

| Escenario | Datos inventados | Resultado esperado dentro de ventana |
|---|---|---|
| normal | Autenticaciones correctas y checkpoint | 3 registros, sin condición nueva |
| auth_burst | 3 fuentes, 9 fallos, checkpoint | 4 registros, 2 reglas activas |
| http_errors | 7 HTTP 5xx, error de aplicación, checkpoint | 3 registros, http_errors |
| change_service | Cambio Linux y servicio Docker detenido, checkpoint | 3 registros, change_service |
| checkpoint | Un checkpoint | Cobertura declarada si indexado sin backlog |

Esperar al menos 5 s entre tandas. Otra auth_burst dentro de 120 s aumenta cuenta a 18 y escala ráfaga a crítica, mismo caso. Un duplicado exacto por ACK perdido no incrementa la cuenta. Pruebas automáticas cubren esa situación sin alterar reloj real.

## 7. Procesamiento durable y contrapresión

Procesar cola, desde gestor web o comando local autorizado, consume máximo ocho lotes por tenant e invocación. Normaliza, inserta con clave única, incrementa cursor/contadores y elimina el trabajo consumido dentro de la misma transacción. Una excepción inesperada revierte fila, cursor, retiro de cola y caso; el operador puede repetir. Un payload HMAC incoherente se marca held con razón integrity, se audita y conserva; se pueden procesar otras tandas. Held ocupa cuota, no existe borrado silencioso ni omisión de integridad.

~~~bash
python -m app.cli siem-tick
~~~

Salida agregada: batches, events, held, pruned, opened, changed, untracked. El operador con base SQLite/keyring puede recorrer tenants ficticios locales; no es autorización web de editor. Ejecuta una vez, no instala worker. Un timer sin solapamiento en una VM propia sería una fase operativa posterior: medir consumo, saturación, demoras, errores y permisos antes de automatizar.

- Cola: 128 tandas incluidas held por tenant, máximo 2048 registros pendientes.
- Tick: 8 lotes, hasta 128 registros indexados por tenant.
- Índice: máximo 2000 registros retenidos/tenant; además casos y auditoría.
- Inventario: hasta 40 activos; cuota previa de 200 casos SOC totales compartidos por reglas métricas y SIEM.

Cola llena: 429 sin consumir secuencia. Casos SOC llenos: indexado continúa, contador untracked informa evaluaciones sin caso. Retención puede podar registros antes de 24h; en memoria está acotado por cantidad. No confundir filas con espacio físico, WAL, throughput sostenido o SLA. No se ha dimensionado producción.

## 8. Correlación temporal

El tiempo reportado puede ser falso o desfasado. Se usan ventanas sobre received, no observed ni processed. Sólo eventos indexados de la generación actual de un activo habilitado y tenant correspondiente, con HMAC verificado. Cota 300 segundos.

| Regla | Ventana | Umbral fijo |
|---|---:|---|
| siem_auth_burst | 120 s | Suma count de fallos Linux, PostgreSQL y aplicación >=5; crítica >=12 |
| siem_http_errors | 120 s | Suma count HTTP 5xx de Nginx >=5; crítica >=20 |
| siem_multi_source_auth | 300 s | >=2 fuentes de fallo de autenticación y >=3 ocurrencias |
| siem_change_service | 300 s | Cambio Linux y servicio Docker detenido coexistentes |

Las cuatro reglas son fijas de aula en v1.5, separadas de las nueve reglas métricas configurables de v1.4. Coexistencia no prueba causalidad, intrusión, identidad ni origen. Las dos reglas de autenticación pueden abrir simultáneamente casos sobre las mismas filas; no sumar como hechos independientes.

El extremo de ventana está incluido (120 s sí, 121 no). Excluye received futuro. Un lote indexado tras más de 300 s puede ser útil históricamente, no abre un caso como si fuera vigente. Tablero reporta demora de indexación y registros tardíos entre filas retenidas con tiempo consistente.

### Cuatro estados y cobertura

- present: registros relevantes alcanzan criterio, aunque falte otro dato.
- clear: criterio no alcanzado, checkpoint indexado de generación actual en últimos 120 s, sin cola pendiente/held de esa generación y sin poda reciente que recortara la máxima ventana.
- unknown: no se alcanzó criterio, pero falta cobertura (checkpoint vencido, backlog, integridad, ventana recortada o reloj).
- inactive: activo deshabilitado.

Checkpoint es declaración sintética, no prueba colección completa de logs efectivos. Ausencia de coincidencias no garantiza seguridad. La poda por cuota de un registro recibido dentro de 300 s marca gap_until (degradación conservadora a nivel de todo tenant); no afirmar falsos negativos. Checkpoint no añade fallos ni actualiza evidencia positiva.

La clave de caso abierto SOC es tenant, asset, rule. Evidencia incluye fuente siem, valor agregado, umbral, intervalo, último número relevante, referencias de hasta diez event_no y cobertura. Signal y severidad desencadenan revisión CAS; una referencia positiva nueva aumenta ocurrencias sin otro caso. Una recurrencia posterior a cierre crea otro ID. La cuenta de evaluaciones positivas no es la cuenta de ataques. Aunque se pode índice, quedan snapshots acotados en SOC, no una reproducción de toda evidencia original.

## 9. Explorador SIEM y gestión de casos

Nueva pantalla: indexados, pendientes, held y casos abiertos; fuentes, demora de indexado, últimos lotes, poda, cobertura y tiempos operativos. Filtros por activo, fuente, código y últimas 1/4/12/24 horas. Cursor descendente event_no; 50 filas interfaz, máximo 100 por petición. SQL fijo parametrizado con tenant. No consultas SQL ni regex de usuario.

Detalle: categoría, cantidad, tres horas, lote, posición, HMAC local verificado y SHA-256 del material. No texto original, secretos, IP, usuarios ni rutas. Sólo gestor del tenant puede entrar; editor ve casos SOC asignados y sus referencias, no explorador global.

Reconocer y asignar un caso a lab-a-editor, iniciar investigación y registrar revisión. Después de >300 s desde último positivo, enviar checkpoint y procesar. Debe quedar clear si existe cobertura; en otro caso unknown. Confirmar cierre. El servidor reevalúa la ventana antes de cerrar: nueva tanda pendiente o checkpoint vencido bloquea cierre incluso si antes parecía clear. Si deshabilitas activo ficticio, inactive y cierre como retired, no recuperación. No se modifica configuración SSH ni se detienen servicios.

Notificaciones siguen siendo feed interno SOC. No se envía correo, SMS, webhook ni mensajes externos; no hay gestión de reintentos de entrega de notificaciones. Se registra y prueba reintento de ingesta en outbox.

## 10. Retención, integridad y archivo

Cada registro tiene HMAC-SHA256 con dominio separado, tenant, número, activo, generación, lote, posición, fuente/código/categoría/severidad, cantidad y tres horas. Se comprueba antes de búsqueda, detalle, exportación y correlación. La cola autentica JSON canónico y contexto. Ante alteración de fila sin llave: siem_integrity 503; preservar evidencia y revisar la instancia sin reescribir tags. Metadatos de estadísticas/flujo no forman cadena antirretroceso externa. El runtime mantiene la misma llave de auditoría con separación de dominio; una clave comprometida invalida confianza local.

Retención máxima 24h desde received y 2000 filas. La búsqueda excluye expirados aunque no se invocó worker; eliminación de filas en tick. No promete borrado de páginas/WAL, backups/copias. La cuota puede podar antes de 24h. Contador pruned acumulado. Auditoría general registra primera tanda por generación, anomalías held y cambios SOC, no todo evento ni cada lectura/búsqueda.

El operador puede exportar sólo un tenant a nuevo archivo privado de LAB32 y verificar sobre HMAC:

~~~bash
python -m app.cli siem-export lab-a siem-a-ensayo.json
python -m app.cli siem-verify siem-a-ensayo.json
~~~

Sobre contiene registros retenidos, tenant, hora, versión, modo sintético y tag de archivo. Permisos privados. No importa, no reactiva ni restaura casos. No token, pero **no cifrado**. Nunca publicar. Exportación es captura de lo disponible, no demuestra completitud; no existe archivo automático ligado a la poda. Exportar manualmente antes de expirar si se necesita. No reemplaza backup. HMAC local no es firma independiente, cadena de custodia legal, WORM o garantía frente a actor con llave. Producción exige custodia/identidad independiente, cifrado, control de acceso, retención y clasificación evaluadas.

Restore SQLite: RESTORE_PENDING, credenciales/estado de flujo eliminados, activos deshabilitados, colas históricas held, casos abiertos desconocidos, registros indexados conservados. No procesa colas restauradas automáticamente. Rotación normal permite indexar tanda aceptada antes de revocar como histórico, nunca correlacionarla como generación nueva.

## 11. Métricas operativas y sesgos

| Medida | Fórmula/alcance |
|---|---|
| Demora de indexación | processed - received, registros retenidos con tiempos coherentes |
| Recepción → apertura (proxy detección) | opened_at - received del último evento referenciado en primera evidencia SIEM |
| Apertura → reconocimiento (proxy MTTA) | stamp transición reconocida - opened_at, si transición permanece en timeline |
| Apertura → cierre (proxy MTTR) | resolved_at - opened_at, casos cerrados |
| Tardíos | Registros retenidos con demora de indexación >300 s |

Media aritmética en segundos y n disponibles; sin muestras no presentar cero. Casos abiertos tienen tiempo de cierre censurado; timeline podada puede omitir reconocimiento, retención reduce población del pipeline. Retired cuenta como cierre operativo, no recuperación técnica demostrada. No se conoce inicio real del ataque, ni se mide MTTD real ni SLA. Antes de usar como KPI contractual: definir población, intervalos, comparación, percentiles, censura y disponibilidad de fuentes.

## 12. Medidas de seguridad y SQL

| Ruta | Autoridad |
|---|---|
| POST /agent/v1/events | Agent revocable, no cookie/Origin, cuerpo 4096 |
| GET /ui/api/siem | Gestor tenant, cookie y cabecera |
| GET /ui/api/siem/events | Gestor; filtro, límite y cursor acotados |
| GET /ui/api/siem/events/{no} | Gestor; ámbito tenant e integridad |
| POST /ui/api/siem/process | Gestor, Origin autorizado, MFA si política exige |
| CLI siem-tick/export/verify | Operador local con keyring, sólo fixture |

Receptor resuelve credencial, toma lock tenant y revalida generación/activo antes de escritura. PK y FK compuestas; UNIQUE para generación/lote/posición. API separa cookie/Bearer/Agent, CSP y no-store; frontend crea nodos de texto, no inserta HTML proveniente de eventos. La fuente no controla severidad ni categoría. PostgreSQL candidato propone FORCE RLS de cuatro tablas, runtime no dueño/BYPASSRLS, sin UPDATE sobre siem_events, sólo lectura autenticada y poda. Lookup inicial de agent_credentials conserva excepción previa; no hay SELECT global de eventos. RLS por tenant no reemplaza autorización de usuario granular. SQL no probado nativamente.

Riesgos pendientes: agente comprometido fabrica declaraciones, DoS, saturación, reloj, alteración con llave, abuso operador, rollback de snapshots, pérdida antes de ingesta, caída worker o de base, sin redundancia. Mitigaciones locales: cuota/contrapresión, HMAC, scopes, revocación, idempotencia, minimización, proceso acotado y rechazo ante incoherencia. No reemplazan threat model y pruebas de despliegue autorizado.

## 13. Prácticas de código

### A. Parser y normalización pura

~~~python
from app.siem_model import parse_fixture, normalize
wire = parse_fixture("LAB32|1800000000|postgres|postgres_auth_failure|3")
print(normalize(wire))
~~~

Resultado: source postgres, código postgres_auth_failure, categoría authentication, severidad warning, count 3, observed epoch. Cambiar fuente a linux manteniendo código incompatible o añadir sexto campo: rechazo. No pegar logs efectivos.

### B. Correlación pura

~~~python
from app.siem_model import correlate
t = 1800000000
rows = [
    {"event_no": 11, "source": "linux", "code": "linux_auth_failure",
     "count": 4, "received": t-60, "observed": t-60},
    {"event_no": 12, "source": "application", "code": "application_auth_failure",
     "count": 3, "received": t-20, "observed": t-20},
]
for code, result in correlate(rows, t, coverage=True).items():
    print(code, result["signal"], result["value"])
~~~

Esperado: auth_burst present (7); multi_source_auth present (2 fuentes, 7); HTTP y cambio/servicio clear. Usar t+301 y coverage=False: unknown cuando vencen ventanas. Con coverage=True, clear. Cambiar primer count a 12: crítico. Es fixture, no ataque real. El motor de producción candidato recibe filas verificadas; ejercicio puro no usa base ni reloj real.

### C. Contratos negativos

~~~bash
python -m unittest tests.test_siem.Models -v
python -m unittest tests.test_siem.SiemContract.test_queue_ack_and_idempotent_index -v
python -m unittest tests.test_siem.SiemContract.test_soc_integration_escalation_metrics_and_clear -v
python -m unittest tests.test_siem.SiemContract.test_tampered_batch_held_and_event_tamper -v
python -m unittest tests.test_siem.SiemContract.test_worker_atomic_rollback -v
python -m unittest tests.test_siem.SiemContract.test_rotation_old_queued_historical_only -v
python -m unittest tests.test_siem.SiemContract.test_retention_and_gap_fail_closed -v
python -m unittest tests.test_siem.EventClient -v
python -m unittest tests.test_web_loopback.WebTLS.test_siem_real_https -v
node --check app/web_static/app.js
node --check tests/browser/smoke_siem.cjs
~~~

Las pruebas de alteración/rollback modifican exclusivamente SQLite temporal. HTTPS real usa puerto efímero loopback y CA propia. No ejecuta JS; smoke visual preparado.

## 14. Anexo de comandos y diagnóstico

| Objetivo | Comando | Naturaleza |
|---|---|---|
| Auditoría general | python -m app.cli audit | Observación local |
| Ayuda emisor | python -m app.agent_events --help | No ejecuta envío |
| Escenario normal | comando sección 6 con --scenario normal | Fixture |
| Fallos simulados | --scenario auth_burst | Datos inventados, no intentos |
| Ventana sin señales | --scenario checkpoint y procesar | Fixture |
| Consumir tanda | python -m app.cli siem-tick | Mutación de cola/casos sintéticos |
| Exportar | python -m app.cli siem-export lab-a siem-a-ensayo.json | Archivo privado, no borrado |
| Verificar archivo | python -m app.cli siem-verify siem-a-ensayo.json | HMAC local |
| Migración fixture | python -m unittest tests.test_siem.SiemContract.test_migration_v5_and_mfa -v | Temporal |
| Regresión | python -m unittest discover -s tests -v | Sólo fixtures |
| Smoke visual | node tests/browser/smoke_siem.cjs con fixture/pin como runbook 08 | Requiere navegador, no validado aquí |
| RLS nativo | SQL 12 de runbook 03 | Sólo PostgreSQL de aula; pendiente |

| Síntoma | Decisión |
|---|---|
| QUEUED pero explorador vacío | Procesar y revisar contadores; ACK no implica indexado |
| Duplicate=True | Misma secuencia/contenido; no suma filas |
| Held o siem_integrity | Preservar evidencia, revisar operador; no forzar |
| Evento sin caso | Revisar ventana, generación y umbral; histórico no equivale a vigente |
| 429 cola llena | Evaluar tandas, conservar pendiente, no saltar secuencia |
| Caso unknown | Falta cobertura, investigar; no cerrar como normal |
| Sin cupo de casos | Saturación SOC; planificar archivado, no borrar ocultamente |
| Referencia no encontrada | Retención del índice, snapshot SOC limitado; buscar archivo si existe |
| Tardío >300 s | Histórico; no alerta vigente |
| Filtro vacío | Revisar fuente/código/activo/horas, permisos y expiración |

## 15. Próxima evolución y gate de aceptación

Siguiente fase recomendada: adaptadores de fuentes reales **sólo en VM propia aislada/autorizada** con allowlist, normalización y minimización antes de envío, offset/rotación, manejo de truncado, checkpoint por fuente, rechazo de secretos, buffering acotado e integridad. Introducir Syslog/journald o logs estructurados propios sin transferir contenido sensible. Separar broker/worker, programación con leases/reintentos/backoff y revisión de DLQ; métricas, carga, reglas temporales configurables, notificación durable y envío externo opt-in, retención/archivo cifrado y ancla independiente. Evitar alert fatigue y concentración de secretos.

Antes de conectar Firmatraza, Deepquery u otro producto: modelo de amenazas, autorización de tratamiento, clasificación/minimización, PKI/mTLS o red privada autorizada, separación de roles, RLS real, disponibilidad/recuperación, capacidad y retención, aceptación navegador, pruebas de carga y revisión independiente. Este laboratorio no acredita una aplicación real.

### Referencias primarias consultadas

- NIST SP 800-92, septiembre 2006, Guide to Computer Security Log Management: https://csrc.nist.gov/pubs/sp/800/92/final
- NIST Log Management Project (estado de la revisión de planificación; distinguir borrador/final): https://csrc.nist.gov/projects/log-management
- OWASP Logging Cheat Sheet, atributos y minimización de registros: https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
- [Runbook 11](11-activos-agentes-v1.3.md) y [runbook 12](12-soc-v1.4.md).
