# Runbook 23 · SIEM v2.5 (candidato): vigilancia autónoma de custodia

**Alcance:** extensión opt-in para LAB32 v2.4, entorno sintético local descartable. No modifica los objetos, la base de datos ni sus políticas. No promueve restauraciones. Gate producción HOLD. El monitor CLI usa SQLite; el núcleo de consulta reutiliza la transacción de historia, pero no se declara un contrato nuevo PostgreSQL hasta validarlo. El exportador es un proceso independiente de loopback, no una API pública.

## 1. Problema operacional

La v2.4 verificaba salud a pedido y permitía generar recibos completos. Eso no es suficiente ante ausencia del operador: una réplica puede fallar, la protección temporal WORM puede acercarse a su término, o el propio verificador puede caer. La falta de una observación es una incertidumbre, no una observación favorable.

La v2.5 separa tres planos:

```mermaid
flowchart LR
 T[Temporizador externo] --> M[Monitor sólo lectura]
 M --> D[SQLite / snapshot por tenant]
 M --> A[S3 A / lectura]
 M --> B[S3 B / lectura]
 M --> F[Snapshot privado agregado, atómico]
 P[Prometheus] --> E[Exporter loopback]
 E --> F
 P --> R[Reglas de alerta]
 R --> U[Operador SOC]
```

El scrape no abre conexiones a la base ni a objetos S3. Nunca publica digest, VersionId, llaves, identidad de activos, contenido de eventos ni identificador de tenant. La snapshot local sí distingue los dos tenants sintéticos para diagnóstico. Los procesos del laboratorio se ejecutan bajo el mismo UID; el directorio separado evita acoplamiento accidental, no constituye aislamiento contra un UID comprometido. No montar archivos de claves ni directorio de BD en un futuro contenedor exporter.

## 2. Contrato y estados

La ronda inspecciona hasta cuatro lotes comprometidos **más recientes** de cada tenant (máximo ocho lotes). Reutiliza el verificador v2.4: binding, ancla de generación, MAC, digest, retención y localizadores. Abre una transacción por tenant; no es un snapshot global. Un lock privado impide solapamiento entre escritores cooperativos. Un fallo de configuración produce ERROR para ambos tenants; un fallo en uno no elimina el diagnóstico del otro.

| Estado | Significado |
|---|---|
| OBSERVED | Todos los objetos de la muestra verificados en ambas réplicas |
| EMPTY | Política activa sin lotes comprometidos; no acredita disponibilidad S3 |
| EXPIRING | Alguna retención observada acaba en seis horas o menos |
| DEGRADED | Alguna réplica no responde por transporte, pero los lotes muestreados siguen legibles |
| HOLD | Corrupción, pérdida de objeto, permisos/retención inválidos o falta de toda copia verificable de un lote |
| INACTIVE | Tenant sin política activa |
| ERROR | No se pudo obtener una observación válida del tenant |

La cobertura parcial genera su propia métrica y alerta. No significa corrupción, sino que **no se ha verificado toda la población**. Una muestra de los lotes recientes tampoco rota por lotes antiguos; por ello no detecta necesariamente la expiración de éstos. Mantener scrub estricto y recibos completos según runbook 22, revisando anclas externas. La comparación periódica de VersionId con recibos previos no está incluida: la inspección detecta corrupción actual, pero no un nuevo VersionId de idénticos bytes sin recibo de referencia.

La snapshot contiene tiempo de inicio y fin UTC, estado, total, muestreados, eventos pendientes y menor retención observada. El archivo se reemplaza atómicamente con fsync. Ante corrupción, permisos inseguros, ausencia o un reloj incoherente el exportador no presenta resultados positivos. La frescura es de 180 segundos desde el **inicio** de la ronda. El snapshot es telemetría local, no un recibo criptográficamente autenticado ni un log inmutable.

## 3. Procedimiento local

Prerrequisitos: laboratorio de v2.4 preparado con dos réplicas S3, credenciales exclusivamente de lectura, keys.json privado y lab.db, no root. En la carpeta del módulo, usar el intérprete del entorno de laboratorio. No utilizar equipos de producción.

```bash
mkdir -m 700 .lab32-custody-metrics
python -m app.custody_monitor --dir .lab32-custodia \
  --metrics-dir .lab32-custody-metrics --authorized-disposable-linux-vm
```

La ronda devuelve 0 sólo con todos los tenants OBSERVED, cobertura completa y outbox vacío. Devuelve 2 cuando se publicó una ronda que requiere revisión (incluido EMPTY), 1 si no se pudo completar/publicar. El resultado no es una orden de renovación ni reparación. Para automatizar, usar un temporizador de usuario de aproximadamente 60 segundos, con tiempo máximo de ejecución de 120 segundos (p. ej. timeout de un servicio systemd de usuario), y nunca ejecutar en paralelo. Si se supera el tiempo, la observación previa caducará. No se presume que todos los GET terminarán dentro del presupuesto total sólo porque exista timeout individual del SDK.

En otra terminal:

```bash
python -m app.custody_metrics --metrics-dir .lab32-custody-metrics \
  --authorized-disposable-linux-vm
curl --fail http://127.0.0.1:9472/metrics
```

El puerto no se publica ni se expone a una red. El ejemplo de prometheus-custody.yml es para Prometheus **nativo en la misma VM**; no reutilizar 127.0.0.1 desde un contenedor diferente. No modifica el Prometheus existente, ni configura Alertmanager real. Ejecutar promtool check config y promtool test rules desde infra/observabilidad cuando la herramienta esté instalada. Configurar una instancia de pruebas en loopback sin destinos externos y revisar las alertas.

## 4. Alertas y actuación

| Alerta | Acción |
|---|---|
| Exportador ausente | Comprobar proceso, puerto y scrape |
| Snapshot inválida/caducada | Revisar temporizador, reloj, permisos y duración; no interpretar el último OBSERVED como actual |
| HOLD/ERROR | Preservar evidencia, detener operaciones de custodia que requieran verificación, revisar integridad y permisos con operador autorizado |
| DEGRADED | Revisar transporte de la réplica y verificar independientemente ambos almacenes |
| Retención próxima a vencer | Revisar inventario y obligaciones; renovación sólo mediante procedimiento aprobado |
| Cobertura incompleta | Verificar lotes no incluidos mediante scrub y reportes; no confundir muestra con certificación |
| Outbox persistente | Revisar worker, capacidad y publicación dual |

Prometheus evalúa reglas cada 15 s; las demoras configuradas son anti-ruido, no garantías de detección. El monitor no escribe en SQL o S3, no amplía retención, no repara objetos ni envía notificaciones externas. La ausencia de alerta no demuestra integridad histórica completa.

## 5. Verificación

```bash
python -m unittest tests.test_custody_monitor -v
python -m unittest discover -s tests -q
cd infra/observabilidad
promtool check config prometheus-custody.yml
promtool test rules test-rules-custody.yml
```

Ocho pruebas nuevas verificadas localmente: SQL SQLite y discos reales con dobles controlados para metadatos S3, réplica caída y corrupción, retención expiring, outbox, aislamiento de scrape, snapshot ausente/corrupta/futura/obsoleta, lock, cobertura parcial (oráculo de proyección) y sustitución de una observación positiva ante fallo de configuración. El HTTP del exporter se comprueba realmente en loopback con puerto dinámico de test. No confundir estos casos con S3 nativo, Prometheus nativo o PostgreSQL de v2.5. El workflow candidato añade regresión y evaluación de reglas mediante promtool.

## 6. Próximas ampliaciones

- Ensayo nativo de monitor contra ambas réplicas S3 y PostgreSQL bajo roles mínimos.
- Inventario paginado, cursor persistente, prioridad al objeto con vencimiento más próximo y cobertura medible de todos los lotes dentro de un SLO.
- Recibos autenticados vinculados al commit y registro de observaciones independiente y anti-rollback.
- Separación real de custodio, verificador y exportador, y pruebas de alertas entregadas al SOC.
- Ningún cambio de retención o promoción sin aprobación operativa separada.

**Registro 27-12-2026 (Chile):** regresión completa local 356/356 en 102,984 s; módulo nuevo 8/8 en 3,715 s; YAML cargado correctamente. promtool/Prometheus no instalados en este executor; evaluación nativa posterior en [GitHub Actions](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52204087272): 2/2 jobs PASS, regresión completa y promtool check config/test rules con Prometheus v3.5.0. No se ejecutó monitor con S3 nativo/PG en la v2.5.
