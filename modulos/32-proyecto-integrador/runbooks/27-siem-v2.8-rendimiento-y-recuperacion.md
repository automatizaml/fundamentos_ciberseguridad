# Runbook 27 · Rendimiento, aislamiento y recuperación de custodia

LAB32 v2.8 candidata. Ensayos reproducibles con datos sintéticos en Linux local, SQLite, dos directorios temporales y metadatos de versión y retención simulados. Solo en una VM propia descartable sin privilegios. Sin destinatarios, servicios externos ni datos de clientes. **Producción en HOLD.**

## 1. Preguntas y alcance

- ¿Qué caudal se obtuvo con la carga ensayada y cuánto tardó en confirmarse el 95 % de los lotes?
- ¿Cada empresa puede recuperar todos sus eventos archivados, sin duplicados ni filas de la otra?
- ¿Una réplica degradada en una empresa genera un único incidente y permite avanzar a la otra?
- ¿Cuántas rondas exige recuperar la confianza en la custodia después de restablecer la réplica?
- ¿Se puede verificar la restauración sin las dos copias disponibles, dejando el candidato sin activar?

La [prueba de ingesta](../app/performance.py) usa cuatro hilos y dos empresas. Cada lote tiene tres eventos. El perfil standard usa 12 activos por empresa y 48 tandas. Son 2 × 12 × 48 = 1.152 lotes nuevos y 3.456 eventos. Cada cuatro tandas se reenvía el último lote de cada activo. Las 288 repeticiones deben recibir confirmación de duplicado y no incrementar las filas. La cola se vacía por ciclos del trabajador y cada evento se verifica. Se incluye la consulta del resumen autorizado.

La [prueba integrada de custodia](../app/custody_load.py) crea una base nueva y dos copias cifradas en disco. Un productor por empresa comienza cada tanda mediante una barrera compartida. Los dos hilos compiten por las escrituras de SQLite. Cada productor usa su propio reloj lógico, con saltos de 901 segundos para cruzar la ventana de archivo sin esperar 15 minutos. El tiempo de ejecución se mide con reloj monotónico. Se comprueba la respuesta, el procesamiento, la salida hacia historia, la escritura de las dos copias y el registro de localizadores. Tras la carga se ejecuta una verificación exhaustiva y se recorre el historial por páginas. El filtro por el activo de la otra empresa debe devolver cero filas. Los números de evento propios deben cubrir la secuencia exacta, sin huecos ni repeticiones.

## 2. Reproducir desde el directorio del módulo

Activar el entorno de laboratorio. Para comparar rendimientos, evitar otras tareas intensivas durante las mediciones. Usar una carpeta de resultados nueva y privada. Las salidas JSON no incluyen claves, rutas de los directorios temporales ni identificadores de activos.

```bash
umask 077
out=$(mktemp -d)
python -m app.acceptance28 --repeat 3 --authorized-disposable-linux-vm > "$out/acceptance.json"
python -m app.siem_scale_bench --repeats 3 > "$out/scale.json"
python -m unittest -v tests.test_acceptance28
python -m unittest discover -s tests -q
```

Para investigar una etapa ejecutar el primer comando con --case custody, --case standard o --case ingest. El [orquestador](../app/acceptance28.py) lanza un proceso nuevo por caso y repetición. Se admiten una, tres o cinco repeticiones. Un proceso hijo fallido, una salida inesperada o superar 240 segundos detiene la serie. Revisar el código de salida antes de usar el JSON. Nunca interpretar un informe ausente como rendimiento cero.

| Medida | Cómo se calcula |
|---|---|
| Filas/s de ingesta | Filas verificadas divididas por el tiempo del ensayo, incluyendo reenvíos, ciclos, consultas y validación. Se excluye la preparación. |
| Filas/s de custodia | Filas archivadas divididas por el tiempo de ambos productores, incluidas sus esperas. El escrutinio posterior, incidentes y recuperación se miden aparte. |
| p95 de ingesta | Percentil 95 de la confirmación de los lotes nuevos. No implica que ya estén indexados. |
| p95 de custodia | Percentil 95 desde la ingesta de un lote hasta su confirmación en archivo dual. Se excluye la espera inicial en la barrera. |
| CPU | Segundos de CPU del proceso divididos por tiempo transcurrido, en porcentaje de un núcleo. Incluye preparación y verificación del caso. |
| Memoria | Máximo residente del proceso hijo en Linux, VmHWM de /proc/self/status dividido por 1.024, en MiB. Incluye intérprete y bibliotecas. |

Los valores resumen son medianas de tres ejecuciones. El p95 publicado es la mediana de tres percentiles, sin mezclar las muestras individuales. Las cargas tienen duraciones cortas y no establecen una capacidad máxima, SLA ni dimensionamiento de servidores.

## 3. Hallazgo operativo y ajuste

En el [operador v2.7](26-siem-v2.7-operacion-incidentes.md), un lote con fallo se mantiene marcado hasta que se revisa nuevamente y termina una pasada completa satisfactoria. El ensayo realiza una pasada inicial sana, inhabilita la lectura de la réplica secundaria de lab-a durante la primera página del ciclo siguiente y mantiene lab-b operativa. Comprueba OPEN, ACK, RESOLVED, con una única incidencia y sin cierre prematuro. Se restablece la lectura justo después de la página fallida.

Para N lotes y tamaño P, el ciclo toma C = techo(N/P) rondas. En esta prueba quedan C − 1 rondas del ciclo fallido y se necesitan C rondas del siguiente. El cierre exige 2C − 1 rondas adicionales. Esta fórmula supone inventario estable, fallo solo en la primera página y recuperación inmediata de la réplica.

| Lotes por empresa | Página | Rondas por ciclo | Rondas tras recuperar la réplica | Espera teórica con pausa de 60 s |
|---:|---:|---:|---:|---:|
| 129 | 4 | 33 | 65 | 65 min más ejecución |
| 129 | 16 | 9 | 17 | 17 min más ejecución |

Las 48 pausas evitadas equivalen a un 73,8 % menos de rondas. El temporizador espera desde el fin de cada servicio. Los minutos son una proyección. Las pruebas consecutivas no durmieron entre rondas. El cierre corresponde a la verificación de custodia, no al tiempo de indisponibilidad del servicio.

El operador admite ahora **--size** de 1 a 32 y conserva 4 por defecto. Para ensayar 16 en la VM preparada, detener primero el temporizador propio y esperar el final del servicio. Mantener las rutas de progreso existentes.

```bash
python -m app.custody_ops run --work .ops --dir .lab32-custodia \
  --metrics-dir .lab32-custody-metrics --size 16 --authorized-disposable-linux-vm
```

Si se usan las rutas alternativas de la 2.6, incluir --progress-a y --progress-b. La opción se aplica a ambas empresas. Se pueden leer hasta 64 copias por ronda de 16 lotes en dos empresas. Verificar el tiempo de las lecturas nativas y el margen frente al límite de 120 segundos del servicio antes de modificar ExecStart. Volver a --size 4 si se pierde margen. La prueba no modifica el temporizador instalado.

## 4. Respaldo y recuperación

Tras comprobar el cierre del incidente, se prepara un respaldo y el registro independiente de comprobación. La prueba marca ambas réplicas como indisponibles en el adaptador local y restaura desde el paquete en otro directorio. Se exige RESTORE_PENDING, 258 objetos y 387 filas verificadas por empresa. Una promoción automática o una diferencia en los recuentos impide aceptar el caso. El directorio temporal desaparece al finalizar.

[Pruebas de aceptación](../tests/test_acceptance28.py). Como ejercicio, explicar por qué contar 387 filas no basta. Dos filas con el mismo número pueden ocultar otra ausente. El caso negativo comprueba que la secuencia exacta detecta ese error. Revisar también los controles de lectura cruzada, límites de página, fallo de un proceso hijo y reenvíos incompletos.

## 5. Evidencia y límites

### Registro del 28 de diciembre de 2026

[Resultados sin redondeos adicionales y detalle por ejecución](../evidencias/v2.8-laboratorio.json). Linux x86_64, Python 3.12.16, SQLite 3.55.0, FastAPI 0.141.1, cryptography 50.0.0. Cada uno de los cuatro perfiles se ejecutó tres veces. Los resultados locales se refieren a las versiones de código de esta entrega.

| Caso | Eventos por ejecución | Filas/s, mediana | p95 en ms | CPU de un núcleo | Pico residente, MiB |
|---|---:|---:|---:|---:|---:|
| Ingesta, 4 activos | 48 | 817,72 | 9,44 | 97,57 % | 69,35 |
| Ingesta, 16 activos | 1.536 | 1.261,71 | 19,40 | 84,13 % | 69,36 |
| Ingesta, 24 activos | 3.456 | 1.216,05 | 19,64 | 81,14 % | 69,36 |
| Custodia, dos productores | 774 | 428,24 | 13,44 | 91,71 % | 101,41 |

En standard se midieron entre 1.190,90 y 1.237,56 filas/s. El caudal mediano no aumentó al pasar de 16 a 24 activos. El tamaño y la duración también cambiaron. Para atribuir esa diferencia a contención se necesitaría variar un solo factor y ampliar las repeticiones. En la prueba de custodia la mediana de preparación del respaldo con registro fue de 0,325 s y la de restauración con verificación de 0,243 s. El pico residente de ese caso incluye la restauración.

Los seis ensayos de fallo de réplica (tres por tamaño de página) terminaron con un único incidente resuelto y sin afectar la otra empresa. El trabajo de recuperación sin pausas consumió una mediana de 0,556 s con páginas de cuatro y de 0,277 s con páginas de 16. La prueba se ejecutó siempre en ese orden sobre datos locales. La caché de disco y los metadatos simulados limitan la extrapolación de los tiempos.

### Cola de procesamiento por empresa

El [ensayo independiente de escala](../app/siem_scale_bench.py) cargó por turnos un activo por empresa y vació la cola después de la ingesta. No simula 16 productores en paralelo. Cada escalón se repitió tres veces. La tabla informa medianas del tiempo de vaciado y del percentil 95 de duración de las rondas del trabajador.

| Empresas | Lotes por empresa | Eventos | Rondas | Vaciado, s | p95 por ronda, ms | Pendientes |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 16 | 96 | 2 | 0,0094 | 4,63 | 0 |
| 4 | 64 | 768 | 8 | 0,0865 | 12,86 | 0 |
| 16 | 128 | 6.144 | 16 | 0,5464 | 51,41 | 0 |

La comprobación independiente `python -m app.archive_acceptance --authorized-disposable-linux-vm` verificó 48 filas en la copia fría cifrada, rechazó dos consultas cruzadas y conservó los originales.

### Decisión de aceptación

- Pasaron 397 pruebas en 127,133 s y las ocho de `tests.test_release_inventory` en una segunda ejecución de 0,002 s. Son 405 pruebas locales en 28 archivos. Se verificaron también compilación Python y sintaxis de app/web_static/app.js con Node 24.24.0.
- La interfaz se probó por HTTPS sobre loopback. El lanzador de Chromium carecía del binario necesario para la validación visual.
- Quedan pendientes la aceptación nativa de estas revisiones con PostgreSQL y sus políticas de aislamiento, dos réplicas MinIO, el temporizador real, Prometheus, Alertmanager y Grafana. No hay resultados de red externa, prueba sostenida ni validación de alta disponibilidad. La revisión del autor y la integración de ramas siguen pendientes.
