# Indexer/OpenSearch: diseño de índices, búsquedas seguras, capacidad y restauración

[Índice](../README.md) · [índices](../10-indices.md) · [consultas](../11-query.md) · [RBAC](../37-rbac.md)

**Estado**: JSON, Python y SQLite de aula comprobados; ningún indexer, API, dashboard ni DLS ejecutado. Ejemplos Query DSL y APIs sólo de referencia, adaptarlos a la versión OpenSearch compatible con el Wazuh desplegado. No instalar un OpenSearch latest sobre Wazuh por coincidencia de nombre; utilizar matriz soportada. No escribir en índices nativos wazuh-alerts-* o wazuh-states-*; sólo índice propio lab26-events-* en cluster descartable, con credenciales de aula. Si no hay sandbox, hacer toda práctica con SQLite y JSON.

## 1. Cómo crece un índice y por qué es diferente de una tabla

Cada campo se analiza o indexa acorde al mapping. Un índice invertido relaciona términos con documentos; doc values sirven para sort/agrupaciones. El documento original (_source) puede mantenerse aunque ciertos campos no se indexen; por eso excluir secretos del mapping no garantiza que no se guarden. Eliminar antes de ingestión. El tamaño primario refleja compresión, segmentos, tipo/doc_values, no solamente suma bytes JSON. Réplica aporta disponibilidad si otro nodo aloja copia. Índice primario repartido en shard(s); demasiados shards penalizan recursos. Un cluster green tiene todos los shards asignados, no certifica que todas las fuentes envíen eventos. Yellow indica primarios disponibles pero réplica(s) no asignadas, red primario(s) no disponibles; leer en contexto de cluster versión y corroborar.

En un nodo de aula, un shard y 0 réplicas para índice de prueba son deliberados; no aplicar a producción para hacer verde dashboard. Un único disco implica pérdida si falla salvo recuperación. Backup no reemplaza réplica, réplica no reemplaza backup: borrado lógico puede propagarse a réplica.

## 2. Definir esquema antes de mandar datos

Abrir [index-template.json](../referencia/index-template.json). Patrón lab26-events-* y prioridad100 (revisar colisiones en sandbox); dynamic strict rechaza campos no previstos. Campos id, tenant, asset, sensor, source, kind, outcome, payload_hash como keyword; timestamp/received date; src_ip ip; flow_id keyword decimal; rule_id long. No usar campos dinámicos por tenant. Si se desea campo nuevo, revisar privacidad, tipos, compatibilidad y migración. Timestamps normalizados UTC por contrato.

En plataforma, elegir estrategia de un índice por dominio/tenant vs índices compartidos con DLS/FLS. Pocos tenants internos y baja tasa pueden usar pocos índices con segregación de lectura; si cliente tendrá acceso directo, requerir evaluación específica, roles por índices y test de agregaciones, exportaciones y snapshots. No crear miles de índices diarios sólo por separar tenants ni consolidar sin control. Para aula usar lab26-events-000001, datos únicamente ficticios. Template se usa para creación futura, no modifica índice existente. El documento de template referencia requiere API propia de versión; si templates coinciden, analizar prioridad y simular/validar antes de crear.

## 3. Consola Dev Tools: consultas y cambios de aula (NO EJECUTADO)

Antes de usar la consola, confirmar visualmente que es cluster sandbox de aula, usuario de mínimos privilegios. No usar credencial administradora como usuario de investigación. Los ejemplos de GET son lectura; PUT/POST son cambios explícitos sólo sobre índice nuevo de aula, requieren snapshot/destino aprobado y autorización separada en sandbox. No ejecutar si el patrón coincide con índices previos. No se suministran comandos de borrado ni URL real. Usar interfaz de consola autenticada ya preparada, TLS validado.

Lecturas de salud:
~~~http
GET /
GET /_cluster/health
GET /_cat/indices/lab26-events-*?v
GET /_cat/shards/lab26-events-*?v
GET /_index_template/lab26-template
~~~

Si devuelve 403, puede ser autorización correcta; no elevar permisos por comodidad. Si índice/template ya existe, elegir nuevo nombre de aula administrado, verificar colisión y no sobrescribir. Health puede indicar problema de asignación aunque el dashboard abra. CAT indices muestra primarios, réplicas, docs y almacenamiento; no interpretar docs.count como número único de eventos de origen sin dedup y metadata. No consultar índices globales de otros tenants. Revisión administrativa y analista son roles distintos.

### Template y creación: proyecto de cambio

En Dev Tools de aula, copiar cuerpo de index-template.json en una operación PUT /_index_template/lab26-template (sólo si no existe y ámbito revisado). Luego PUT /lab26-events-000001 con cuerpo vacío si template fue aceptado, verificar GET /lab26-events-000001/_mapping y /_settings. No ejecutar estos cambios fuera de VM nueva. Comparar propiedades con contrato. No confundir status acknowledged con que la búsqueda recupere datos.

Documento propio:
~~~json
{
  "id":"evt-a1",
  "tenant":"a",
  "asset":"firma-a",
  "sensor":"app-a",
  "source":"app",
  "kind":"auth",
  "outcome":"denied",
  "timestamp":"2026-12-26T12:00:00Z",
  "received":"2026-12-26T12:00:03Z",
  "payload_hash":"fixture-demo-not-real-hash"
}
~~~

Este ejemplo de hash es etiqueta ficticia; si se usa el flujo integrador, generar hash real mediante eventos.normalize. En aula sólo: PUT /lab26-events-000001/_create/evt-a1 con ese cuerpo. Repetir mismo create en sandbox debe señalar conflicto de existencia; no interpretar como éxito sin comparar documento. Otra creación con evt-b1 y tenant=b permite prueba de acceso (con escritor de b autorizado en diseño). Caso negativo campo desconocido extra_de_aula: esperar rechazo por dynamic strict; no modificar template para aceptar basura, comprobar que no se añadió fila. Revisar status individual. Estos cambios no se han ejecutado.

### Consultar y validar

Consulta exacta de lectura:

~~~http
GET /lab26-events-000001/_count
{
  "query": {
    "bool":{"filter":[{"term":{"tenant":"a"}},{"term":{"outcome":"denied"}},{"range":{"timestamp":{"gte":"2026-12-26T00:00:00Z","lt":"2026-12-27T00:00:00Z"}}}]}
  }
}
~~~

Esperado un documento con evt-a1 en dataset manual, no los cuatro del integrador SQLite (datasets distintos). Consultar POST /lab26-events-000001/_search con cuerpo de query-denied.json en consola autorizada; POST search no es mutación de documentos. La agregación terms devuelve top activos, date_histogram serie. Query-health.json calcula máximo received por sensor consultado; compara con inventario esperado para missing sensor. Para verificar no match, query denied del mismo tenant en rango fuera de fecha. Si no aparece documento recién escrito, revisar refresh/latencia, no forzar refresh global ni aumentar heap a ciegas.

**count vs hits vs agregaciones**: hits.total incluye relación eq/gte según configuración y track_total_hits; _count obtiene conteo para query, puede tener shard failures. Rechazar conclusión si timed_out/failed/shard errors. No paginar tamaño inmenso: usar sort temporal e ID y estrategia versionada de PIT/search_after cuando proceda en sandbox, cerrar PIT y limitar exportación. No exportar raw logs.

## 4. Permisos reales: ensayo de aislamiento

Definir matriz de roles con usuario escritor-a (crear en índice/alcance a), analista-a (lectura redactada de a), analista-b y admin separado. OpenSearch DLS/FLS y roles por índice según versión: revisar [DLS](https://docs.opensearch.org/latest/security/access-control/document-level-security/) y configuración del plugin de seguridad, no aplicar roles JSON ilustrativos como API. Roles de dashboard almacenan objetos; no sustituyen permisos de datos. Priorizar índices de aula separados si política del alumno exige aislamiento verificable sin DLS. Si se usa DLS, comprobar roles combinados, permisos de índice, búsquedas directas y agregaciones. Usuario puede tener roles adicionales que concedan acceso. No confiar en filtro tenant en consulta.

Matriz mínima:
| Identidad | Operación | Esperado |
|---|---|---|
| analista-a | buscar a sin filtro cliente | sólo a |
| analista-a | buscar b explícitamente | 0 o acceso denegado según política |
| analista-a | terms tenant | nunca b |
| analista-a | exportar | sólo campos/filas permitidos |
| escritor-a | modificar roles, borrar índice, leer b | denegado |
| admin | cambio reglas/roles | auditado, aprobación diferenciada |

Probar con usuarios distintos, no simulando en admin. Verificar que error o autocomplete no revela nombres de b. Si aparece b, detener, corregir rol y repetir; no marcar como aprobado. Mostrar resultado negativo de SQLite modelado no sustituye DLS. El índice experimental contiene datos ficticios y se descarta con VM, no realizar delete de índices en ejercicio.

## 5. Ciclo de vida, sizing y continuidad

Raw 50 EPS×1000 bytes×30d=129,6 GB. Index factor medido 1,2, réplica1, reserva20%→388,8 GB; backups excluidos. En piloto nodo solo con factor1,2, replicas0 y 20%→194,4 GB. Evaluar por fuentes: alertas (tasa menor), EVE flow potencialmente alta, errores y salud. Estimar picos, merges, JVM heap y snapshot. Medir tamaño primario (no doble contar réplica), EPS unique, bytes por evento, rejects, lag. Un volumen de cluster lleno puede impedir escritura aunque reglas funcionan. Definir SLO de alerta de espacio y capacidad de expansión temprana.

ISM por edad/tamaño, rollover y estados read-only; diseñar política de papel con retención por clase, hold y aprobación. No instalar ISM con delete automático en ejercicio. Dato por clase: alertas investigadas durante periodo aprobado; salud agregada más larga si bajo riesgo; raw no se conserva por defecto. Snapshot con repo autorizado, destino separado, cifrado/permiso y restauración de versión compatible. Política de no borrar si hold. Snapshot no representa toda aplicación ni sustituye backup del manager y configuración. Planear migración y compatibilidad; no mezclar snapshots de cluster/versiones sin manual.

Restauración de aula: dataset mínimo, registrar conteo y hash/identidad, tomar snapshot con procedimiento oficial en repositorio de prueba separado, restaurar a índice con nombre nuevo en cluster aislado, comparar mapping, count, consultas por tenant con usuario de prueba, latencia/reinicio. No restaurar sobre original ni solicitar tokens. Si versión incompatible, datos no recuperables, role mapping no restaurado o consulta distinta, marcar FAIL y abrir acción. En laboratorio snapshot.py se verifica sólo SQLite en memoria. RPO/RTO deben medirse en entorno real autorizado antes de afirmar continuidad.
