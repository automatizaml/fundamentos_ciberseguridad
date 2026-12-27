# Runbook 12 · LAB32 v1.4 — Centro de Operaciones de Seguridad (SOC) de aula

**Objetivo:** transformar mediciones autenticadas en casos de seguimiento, practicar investigación, decisión y retest con evidencias limitadas y reproducibles. Se conserva el SaaS documental, sus controles de identidad, el inventario y la comunicación HTTPS local de v1.3. No se conecta infraestructura de clientes. Gate HOLD; no es un SIEM, EDR, servicio gestionado ni SOC de producción.

> Documento histórico v1.4. Migración vigente a esquema 7 en [runbook 14](14-siem-v1.6-recoleccion.md); los casos SOC también reciben cuatro reglas temporales SIEM.

## 1. Fundamentos: distinguir medición, hallazgo, alerta y caso

Una observación es un valor y su contexto: por ejemplo, un agente de un servidor ficticio informó 97% de ocupación del volumen raíz a una hora determinada. El valor, por sí solo, no prueba una intrusión. Puede representar carga legítima, un problema de planificación, una medición errónea o una condición de seguridad a investigar.

Un hallazgo aplica una regla a la observación: 97% supera el umbral crítico de 95%. La importancia del hallazgo depende del activo, el servicio, la sensibilidad de los datos, redundancia, alcance e impacto de una interrupción. Una alerta de monitoreo es la activación de una condición. Un caso operativo agrupa alertas relacionadas en el tiempo y les asigna tratamiento, responsable, evidencia y criterio de cierre.

En un SOC real se combinan distintas fuentes y se verifican hipótesis; la respuesta a incidentes es un componente de la gestión del riesgo, no sólo una pantalla. NIST SP 800-61 Rev. 3 (abril de 2025) sitúa preparación, detección, respuesta y recuperación dentro de las actividades de gestión de riesgos del CSF 2.0. LAB32 practica una parte pequeña de ese flujo: detectar condiciones acotadas, gestionar casos, revisar evidencia y verificar recuperación. No afirma conformidad con NIST ni identifica ataques o responsables.

### Objetivos medibles

- Generar un caso desde una muestra ficticia y conservar una evidencia mínima asociada a la regla.
- Demostrar que un ACK perdido o repetido no crea casos duplicados y que un nuevo reporte puede aumentar la severidad.
- Separar el estado de la señal del flujo del incidente, impedir cierre sin comprobación y permitir una nueva ocurrencia después del cierre.
- Asignar un caso a un editor ficticio sin habilitar acceso al inventario completo ni al contenido de otras organizaciones.
- Verificar integridad local, controles CSRF, revisión optimista y política MFA; probar fallos y cuarentena.

## 2. Arquitectura

~~~mermaid
flowchart LR
 A["Agente: muestra sintética"] -->|"HTTPS + Agent"| B["API recepción"]
 B --> C["Tenant lock y transacción"]
 C --> D["Muestras · 48 por activo"]
 C --> E["Motor de nueve reglas"]
 E --> F["Casos y señales"]
 F --> G["Cronología acotada + auditoría"]
 G --> H["Centro SOC"]
 I["Evaluación de activos (gestor / CLI local)"] --> C
 J["Gestor · política y asignación"] --> H
 K["Editor · sus casos asignados"] --> H
~~~

No existe canal de control en sentido inverso. El usuario no puede enviar un script, comando, URL de destino, expresión libre de detección, consulta SQL, ruta del host ni orden de remediación. El agente envía telemetría estructurada. Las acciones correctivas del SOC son **declaraciones en la bitácora**; no ejecutan cambios.

### Componentes y responsabilidades

| Archivo | Responsabilidad |
|---|---|
| app/soc_rules.py | Modelo declarativo, umbrales y evaluación pura |
| app/soc.py | Dedupe, persistencia, prioridades, cronología, RBAC, asignación, CAS y cierre |
| app/assets.py | Integra reconciliación en heartbeat y revocación del agente |
| app/web.py | Contratos HTTP de sesión humana, CSRF y validación |
| app/web_static/app.js y style.css | Cola, filtros, indicadores, detalle, evidencias, responsables, notificaciones y configuración |
| app/cli.py | Evaluación explícita de activos en SQLite de aula |
| app/migrations.py | Esquema v5 y migración transaccional |
| infra/postgres/09-v5-soc.sql, 10-v5-soc-contract.sql | Migración y contratos RLS candidatos, no ejecutados |
| tests/test_soc.py | Laboratorio automático: reglas, transacciones, integridad y roles |

## 3. Instalar o migrar sin perder la base de aula

En instalación nueva usar [runbook 01](01-local.md): Python 3.12, dependencias verificadas y CA efímera local. El esquema nuevo es 5. El proyecto no realiza migraciones silenciosas al iniciar el servidor.

Para actualizar una base ficticia v1/v2/v3/v4: detener Uvicorn y Compose; comprobar los archivos de aula; generar y verificar una copia con nombres inéditos. No reutilizar rutas ni borrar directorios. El flujo de recuperación está documentado en [runbook 04](04-backup-restore.md).

~~~bash
python -m app.cli audit
python -m app.cli backup antes-v5.enc
python -m app.cli ledger antes-v5-ledger.json
python -m app.cli restore antes-v5.enc antes-v5-ledger.json candidato-antes-v5.db
# candidato RESTORE_PENDING; no iniciar la aplicación sobre el candidato.
python -m app.cli migrate
python -m app.cli migrate
python -m app.cli audit
python -m unittest discover -s tests -v
~~~

Primera migración esperada desde v4: version=5 y changed=true; la repetición devuelve changed=false. En una nueva instalación v5 devuelve changed=false desde el primer intento. En caso de un fallo, detener procedimiento, revisar esquema e integridad y conservar copia; no eliminar la base para salir del error. La migración valida el ledger y referencias y crea las cuatro tablas SOC con índices en la misma transacción. No genera casos retrospectivos durante DDL. La primera evaluación autorizada puede analizar las últimas muestras aún frescas bajo la política actual.

El candidato de restore permanece en cuarentena: sesiones revocadas, credenciales de agente eliminadas, activos deshabilitados y señal de casos abiertos marcada desconocida. Se conserva la última evidencia histórica y no se confunde un backup con una observación actual. Las decisiones de cierre no se toman desde un candidato. No se promociona automáticamente; el backup tampoco convierte el SOC en un repositorio independiente o inmutable de evidencias.

## 4. Motor de detección declarativo

Las reglas son funciones puras del último snapshot relevante, reloj del receptor, estado del activo y política. No realizan consultas de red ni recolectan datos nuevos.

| Regla | Default | Condición y semántica |
|---|---|---|
| disk_capacity | 85/95 % | Advertencia >=85, crítica >=95. Alta ocupación raíz |
| memory_pressure | 85 % | Advertencia por presión según MemAvailable |
| load_pressure | 150 % | Advertencia por carga normalizada; no es CPU utilizada |
| certificate_expiry | 14 días/0 | Advertencia <=14, crítica <=0, certificado público informado |
| ssh_password_auth | enabled | Advertencia de configuración estática, no efectiva |
| metrics_unknown | algún null | Información cuando una muestra fresca carece de métricas básicas |
| agent_stale | 180 s | Advertencia si tiempo desde la última **recepción nueva** supera umbral |
| required_service | ninguno por defecto | Advertencia cuando alguna unidad expresamente requerida informa no activo |
| multiple_signals | 2 | Coexistencia de al menos N señales independientes del catálogo de métricas/servicios |

Las configuraciones son números enteros acotados y listas cerradas. Se puede cambiar disco, memoria, carga, días de certificado, tiempo sin reporte, mínimo de correlación, reglas habilitadas y cuatro servicios requeridos. El umbral crítico de certificado (0 días) permanece fijo. La cuota de casos no es modificable mediante esta API. No se admite introducir Python, regex, reglas YARA, SQL ni expresiones dinámicas.

La regla multiple_signals es **correlación por coexistencia en un snapshot del mismo activo**, no correlación entre hosts, causalidad, predicción de ataques ni clasificación MITRE. Excluye el propio resultado, la falta de medición informativa y el stale. Se eleva a crítica si se cumplen dos o más condiciones críticas dentro del propio criterio. Puede existir al mismo tiempo que los casos individuales; no sumar esas filas como incidentes independientes para valorar exposición financiera.

### Semántica en cuatro valores

| Señal | Interpretación |
|---|---|
| present | Observación fresca cumple la condición (stale usa edad del receptor) |
| clear | Observación suficiente y fresca no cumple la condición |
| unknown | No hay reporte válido, dato es nulo/ambiguo, reloj retrocedió o reporte obsoleto |
| inactive | Activo o regla deshabilitado; o requisito de servicio no configurado |

No validar recuperación con un valor desconocido. En correlación, si las condiciones desconocidas podrían alcanzar el mínimo, el resultado sigue desconocido. Para servicios, basta uno requerido reportando no activo para activar; si ninguno falla pero al menos uno es desconocido, el estado es desconocido. El método de v1.3 y sus límites están descritos en [runbook 11](11-activos-agentes-v1.3.md).

La pantalla anterior de activos conserva su indicador informativo de v1.3 con umbrales fijos (incluido stale de 180 s). Las reglas configurables del SOC se gestionan de forma separada por tenant; sus resultados y el estado del panel de inventario pueden divergir, por diseño. La autoridad del **caso** es el SOC, no esa etiqueta del inventario.

## 5. Deduplicación, episodios, frecuencia e invariantes

La clave de agrupación es (tenant, asset, rule). Un índice único parcial permite sólo un caso **no cerrado** por combinación. Una primera condición activa crea un caso, agrega primera evidencia y audita apertura. Un heartbeat adicional fresco de la misma condición actualiza última evidencia y contador sin abrir otro. Una condición puede pasar a recuperada y volver a activa antes de que el caso se cierre: sigue siendo el mismo caso y se registra el cambio. Una recurrencia después de cerrar crea otro ID.

La severidad de la última condición activa puede bajar, pero peak conserva el máximo del episodio. La cola ordena casos activos antes de los cerrados, prioridad máxima y último cambio. Esto evita que un problema antes crítico desaparezca de las prioridades por una sola caída bajo el umbral. No se implementa histéresis de múltiples muestras ni ventanas estadísticas; un dato fresco puede cambiar una señal. Una decisión real debe validar persistencia de recuperación con evidencia adicional.

Un replay exacto de la última secuencia retorna ACK histórico antes de la reconciliación. Un evento de caso nuevo y la nueva muestra se guardan en la **misma transacción**. Si falla el SOC, se revierte también la recepción y se puede repetir la pendiente. La prueba de fallo transaccional inyecta una excepción de fixture y confirma este comportamiento. No hay cola asíncrona ni alta disponibilidad; la consistencia se prioriza sobre el procesamiento independiente. En un sistema mayor sería razonable evaluar outbox transaccional y consumidores idempotentes.

El contador occurrences representa evaluaciones positivas: una muestra nueva que sigue activa, o entrada a la condición después de estado distinto. Un sweep repetido sin nueva muestra no suma repeticiones. Un cambio de política que activa una condición previamente retirada también puede activar una nueva observación sobre la última muestra fresca; no interpretar el contador como número de ataques.

## 6. Gestión de incidentes de aula

~~~mermaid
stateDiagram-v2
 [*] --> Nuevo
 Nuevo --> Reconocido
 Reconocido --> Investigando
 Investigando --> Cerrado: señal recuperada o retirada + confirmación
 Cerrado --> [*]
~~~

El flujo de trabajo y la señal son independientes. Reconocer significa que alguien toma conocimiento; investigar, que comienza la revisión; cerrar, que se cumple un criterio operativo de cierre. No implica que el sistema esté globalmente sano.

Para cerrar, el caso debe estar investigando, la condición registrada debe ser clear o inactive, el servidor vuelve a evaluar el snapshot vigente y debe confirmar el mismo estado, y se exige confirmación explícita. Si la evidencia caducó entre la última evaluación y el cierre, el servidor lo rechaza. Una resolución recovered significa que la condición no se cumple bajo la política vigente (también podría haber cambiado el umbral, por lo que no prueba que se efectuó una remediación física); retired significa que se retiró el activo o regla sin demostrar recuperación. No se permite cerrar una señal activa o desconocida. Si una señal vuelve después del cierre, un nuevo caso conserva la separación entre episodios.

### Asignación y bitácora

El gestor puede asignar a un editor o gestor habilitado de la propia organización. El editor sólo ve sus casos asignados y su cronología, puede reconocer, investigar, registrar acciones y cerrar con el criterio anterior. No puede asignar, ver el inventario general ni alterar reglas; un editor revocado o degradado pierde acceso en la siguiente autorización. Un lector no tiene acceso SOC. El gestor puede retirar la asignación; los casos sin responsable aparecen en un indicador operacional.

Las acciones son registros declarativos del catálogo:
- revisar capacidad, salud de servicio, certificado, configuración o comunicación;
- revisar evidencia;
- validar retest.

Para cada registro se declara planificada, completada o bloqueada. No se ejecuta ninguna remediación y no se comprueba que una acción declarada completada haya sido efectivamente aplicada. No aceptar mensajes libres, secretos, datos personales, archivos o logs reales en este flujo.

## 7. Evidencia e integridad

Cada caso almacena la primera y última evaluación relevantes: código de regla, revisión de política, señal, severidad, modo, número de muestra, fechas, valor y umbral. El valor puede ser un entero, un estado, una lista cerrada de reglas/servicios o null. No contiene token, contraseña, dirección IP ni rutas de archivos. Primera evidencia permanece aun si el historial de muestras se poda. Última evidencia refleja el último cambio, muestra nueva o evaluación por cambio de política, no necesariamente el instante actual de cada GET. La columna de última observación positiva no equivale al último evento administrativo.

Cada snapshot de evidencia recibe HMAC-SHA256 con separación de dominio, tenant, identificador de caso y primera/última. Las entradas de cronología se autentican con evento_no, timestamp, actor, tipo y detalles; se comprueba también la secuencia esperada de las últimas 48 entradas. Ante incoherencia, el detalle y el siguiente cambio que verifica la evidencia fallan con soc_integrity. Los tags no se entregan al navegador, pero se muestran SHA-256 de snapshots para identificar el material.

**Límites:** el HMAC verifica integridad local contra alteraciones sin clave, no es una firma externa, prueba de identidad independiente, cadena de custodia procesal ni protección contra un atacante con acceso al keyring. El índice de eventos es metadato de la misma base; no aporta un ancla externa antirretroceso. La auditoría HMAC general de LAB32 registra evento y objeto, no contiene una copia de todo detalle. No sustituye almacenamiento WORM o una cadena de custodia formal. Las políticas se guardan con revisión vigente; los snapshots conservan umbral/revisión aplicados, pero esta versión no mantiene un archivo completo de todas las configuraciones históricas.

En una investigación real se necesita preservar, autenticar, clasificar y controlar acceso a fuentes originales bajo autorización. Este ejercicio sólo usa snapshots de telemetría de aula; no adquiere evidencia forense de un equipo real. OWASP Logging Cheat Sheet da orientación sobre no registrar material sensible innecesario, incluyendo identificadores de sesión sin protección; aquí se excluyen secretos y no se recopilan logs.

## 8. Panel web y primer ejercicio de extremo a extremo

1. Iniciar LAB32 según runbook 01. Abrir https://127.0.0.1:9443/ con la CA propia; entrar como lab-a-manager.
2. En Activos y agentes registrar vm-soc-fixture y guardar la credencial de única visualización en archivo privado según runbook 11.
3. Ejecutar el agente Python sintético una vez, luego tras 30 segundos y luego tras otros 30 segundos. La tercera muestra simulada informa disco 88%; no usar métricas del host real.

~~~bash
python -m app.agent_client --token-file .lab32-agent/token \
  --state .lab32-agent/state.json --ca .lab32-tls/ca.pem
~~~

4. Abrir **Centro SOC**, actualizar, encontrar Capacidad de disco. El caso aparece nuevo, prioridad advertencia, sin responsable.
5. Revisar primera evidencia y evidencia más reciente. Reconocer el caso y asignarlo a lab-a-editor. Registrar acción de capacidad planificada.
6. Cerrar sesión, entrar como lab-a-editor y verificar que el caso existe sólo porque se asignó expresamente. No debería ver la configuración de reglas ni las operaciones de asignación. Iniciar investigación.
7. Con la cuarta muestra sintética el disco vuelve a 42%. Actualizar y verificar señal recuperada; registrar retest y cerrar explícitamente. Si han transcurrido más de 180 s sin nueva señal, el cierre debe bloquearse.
8. Una nueva muestra positiva posterior a un cierre crea otro caso. Revisar auditoría, guardar sólo evidencia sintética y no exportar credenciales.

La nueva pantalla contiene cuatro indicadores de cola (abiertos, prioridad crítica, sin responsable y cerrados), agrupamiento por activo, tabla filtrable, cronología, primera/última evidencia, notificaciones internas y formulario de reglas. El gestor ve la organización; el editor sólo el ámbito asignado. Las notificaciones muestran los 20 últimos eventos relevantes de los casos visibles (apertura, escalamiento, cambio de señal, asignación); no se envía correo, SMS ni webhook. No se conserva estado leído/no leído.

## 9. Detectar ausencia de contacto aunque el agente no envíe nada

La ausencia no genera por sí sola una nueva solicitud HTTP. Para detectarla se requiere un proceso de evaluación periódico o una evaluación explícita. Pulsar Evaluar activos desde la pantalla como gestor. El receptor consulta el último heartbeat conocido y actualiza señales/casos. Una máquina inscrita que aún nunca reportó queda pendiente/desconocida, no se presume caída; la regla stale comienza después de un reporte recibido. No se escanea ni se hace ping al activo.

El operador local autorizado del laboratorio puede ejecutar una evaluación de **todos los tenants del SQLite sintético**, con acceso a keyring y base, sin HTTP ni una sesión web. Este es un contexto operacional distinto; no dar esta capacidad a usuarios de la aplicación.

~~~bash
python -m app.cli soc-sweep
~~~

La salida agregada contiene assets, opened, changed y untracked. Se ejecuta una vez y termina; no inicia un daemon. Un operador de una VM experimental podría programar la misma invocación cada minuto mediante un timer de servicio con rutas absolutas, usuario no privilegiado, WorkingDirectory del laboratorio y política de no solapamiento. No se instala ni se habilita un timer en esta entrega; antes de programar, validar control de bloqueo, errores, consumo, logs mínimos, permisos y limpieza de temporales. Sin sweep, no se puede garantizar el plazo de detección de pérdidas de contacto. En ejecución cada 60 s, un umbral de 180 s produce un retraso adicional de hasta un intervalo ideal de sondeo más demoras reales; medir, no prometer SLA.

## 10. Seguridad de API y base de datos

| Ruta de navegador | Método/permiso |
|---|---|
| /ui/api/soc | GET, gestor o editor asignado |
| /ui/api/soc/{id} | GET, gestor del tenant o editor asignado |
| /ui/api/soc/rules | PUT, gestor |
| /ui/api/soc/sweep | POST, gestor |
| /ui/api/soc/{id}/assign | POST, gestor |
| /ui/api/soc/{id}/transition | POST, gestor o editor asignado |
| /ui/api/soc/{id}/action | POST, gestor o editor asignado |

Todas las solicitudes web usan cookie segura y X-Lab32-Request; las mutaciones requieren Origin autorizado. El cuerpo de rutas SOC está limitado a 4096 bytes y los modelos rechazan campos adicionales. Los UUID se validan, no se confía en tenant o rol recibidos del cliente. Los tokens Agent no autentican el panel. La política require_manager_mfa_for_identity_admin opcional exige MFA también en operaciones SOC de gestor; no afecta al heartbeat automático ni al operador SQLite con acceso directo a base y llaves.

Las modificaciones humanas llevan expected_revision. Una revisión obsoleta responde 409; reabrir caso en lugar de forzar escritura. Las observaciones repetidas que no cambian señal o severidad no invalidan revisiones de forma innecesaria; al cambiar la señal/severidad sí se incrementa. Las acciones correctivas, transiciones y asignación se serializan bajo lock por tenant y CAS. Nunca convertir un conflicto en éxito silencioso.

Tablas:
- soc_policy: una política por tenant con revisión;
- soc_incidents: casos, FK compuestas a activos/usuarios del mismo tenant, índice único parcial de caso activo;
- soc_events: cronología autenticada con PK tenant/caso/número;
- soc_overflow: contador agregado de evaluaciones positivas sin caso por falta de cupo.

La cuota es 200 casos totales por tenant, incluidas resoluciones, y 48 entradas por caso; primera/última evidencia en el caso no se podan. Máximo 9600 entradas de cronología por tenant, además de casos y auditoría general. No implica una cota física exacta para SQLite/WAL. Cuando se alcanza la cuota se siguen aceptando heartbeats, se registra la saturación y se muestran evaluaciones no representadas; el contador no es cantidad de casos únicos. No se elimina evidencia silenciosamente. No existe aún archivado/exportación y reapertura de cupo; requiere diseño de retención y aprobación del operador antes de crecimiento real. La auditoría general no se acota por estas cuotas y necesita retención/archivo seguro antes de producción.

Las SQL 09/10 proponen FORCE RLS para las cuatro tablas con contexto tenant obligatorio, rol runtime no dueño y sin BYPASSRLS. PostgreSQL nativo y proxy Compose pendientes. La autorización por asignación sigue en aplicación; RLS separa tenant, no rol/propietario de caso. Una conexión runtime comprometida no queda limitada a un editor asignado; reducir privilegios y revisar SQL antes de staging. No probar en servidores ajenos o en bases productivas.

## 11. Prácticas de código y diagnóstico

### Práctica A: motor de reglas puro (sin API, ni lectura del equipo)

~~~python
from app.agent_collect import synthetic
from app.soc_rules import Rules, evaluate

now = 1800000000
payload = synthetic(1, now).model_dump()
payload["disk_used_pct"] = 96
payload["memory_used_pct"] = 89
snapshot = {"enabled": True, "sample_no": 1, "received": now, "payload": payload}
out = evaluate(Rules(), 0, snapshot, now)
for rule, signal in out.items():
    if signal["signal"] == "present":
        print(rule, signal["severity"], signal["value"])
~~~

Resultado esperado: disk_capacity critical 96, memory_pressure warning 89, multiple_signals warning con ambas reglas. Modifica memoria a 60: debe desaparecer la condición de correlación si no hay otros desconocidos relevantes; si algún campo es desconocido y podría completar el criterio, correlación puede quedar unknown. Repite con now+181: stale se activa y las métricas antiguas quedan unknown. No se toca el reloj del ordenador.

### Práctica B: comprobar concurrencia, integridad y recuperación

~~~bash
python -m unittest tests.test_soc.RuleTests -v
python -m unittest tests.test_soc.SocContract.test_group_replay_and_escalation -v
python -m unittest tests.test_soc.SocContract.test_scope_assignment_and_reassignment -v
python -m unittest tests.test_soc.SocContract.test_workflow_retest_and_recurrence -v
python -m unittest tests.test_soc.SocContract.test_tampered_evidence_and_timeline_fail_closed -v
python -m unittest tests.test_soc.SocContract.test_heartbeat_atomic_case_failure -v
python -m unittest tests.test_soc.OperatorSweep -v
python -m unittest tests.test_web_loopback.WebTLS.test_soc_real_https -v
node --check app/web_static/app.js
~~~

Los tests crean base y cuenta efímeras; la prueba de alteración de evidencia modifica únicamente su fixture temporal. Nunca manipular directamente el archivo de una instancia activa para repetirla. La prueba TLS real abre un puerto efímero loopback, usa CA explícita y autenticación, y comprueba el recorrido de agente a caso y reconocimiento. No renderiza JavaScript.

### Diagnóstico

| Observación | Posible causa | Acción autorizada en el laboratorio |
|---|---|---|
| No veo un caso | Umbral no alcanzado, autor no asignado, regla no habilitada | Revisar política, datos sintéticos y rol |
| Sin nuevos casos tras parar agente | No se ejecuta sweep, no había reportado aún | Evaluación explícita y revisar timestamps |
| 409 soc_stale | Edición concurrente o señal cambió | Actualizar detalle y decidir de nuevo |
| 409 soc_unverified | Señal activa/desconocida o muestra caducada | Preservar evidencia, verificar recuperación mediante nueva muestra; no forzar |
| 503 soc_integrity | Evidencia HMAC incoherente o timeline incompleta | Detener análisis del caso, revisar copia/llaves con operador, no reescribir para ocultar |
| Caso retirado | Activo o regla deshabilitado | Documentar retirada, no afirmar recuperación |
| Contador untracked aumenta | Límite de casos alcanzado | Detener ampliación del fixture, estudiar archivado; no borrar evidencia |
| El panel de activos no coincide con SOC | Umbrales fijos v1.3 frente a configurables v1.4 | Interpretar el caso con su propia política y revisión |

## 12. Evaluación y roadmap

Este SOC demuestra integración de reglas, casos y control de acceso en una aplicación local, no madurez operativa de producción. Para una expansión profesional: separación de ingestión y procesamiento, outbox/cola acotada, normalización de eventos de logs **autorizados y minimizados**, reglas temporales, fingerprint y ventanas, fuentes independientes, notificación local durable con reintentos y dedupe, evidencia cifrada/anclada externamente, archivado y expiración revisados, métricas MTTD/MTTA/MTTR con timestamp de cada etapa y tratamiento de censura (casos no cerrados), separación de roles SOC, acceso remoto privado con PKI y revisión, PostgreSQL/Compose, test de carga y aceptación real de navegador.

Criterio pedagógico de esta versión: reproducir las 178 pruebas locales, explicar la separación entre condición y caso, justificar el cierre con evidencia, comprobar aislamiento del editor y explicar las limitaciones de integridad y retención. No usar el laboratorio como SOC operativo ni como certificación de Firmatraza, Deepquery o equipos de clientes.

### Referencias primarias consultadas

- NIST SP 800-61 Rev. 3, abril de 2025, recomendaciones de respuesta a incidentes en gestión de riesgo: https://csrc.nist.gov/pubs/sp/800/61/r3/final
- OWASP Logging Cheat Sheet, minimización, protección, diseño y prueba de registros: https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
- [Runbook 11](11-activos-agentes-v1.3.md): producto y contrato de agente local de LAB32.
