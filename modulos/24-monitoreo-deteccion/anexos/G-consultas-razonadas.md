# Anexo G — Consultas de observabilidad razonadas: PromQL, LogQL y diagnóstico

[Índice](../README.md). Las expresiones de motores son ejemplos **NO ejecutados**; las aritméticas y los datos de los laboratorios locales sí se ejecutaron. Toda serie y etiqueta de ejemplo es sintética. No usarlas en un datasource real conectado sin autorización. La gramática, nombres y disponibilidad de métricas dependen de versiones. Si una expresión retorna empty, no confundir con cero, validar contexto, rango y fuente.

## 1. PromQL: diseñar la pregunta antes de la consulta

El motor evalúa a un instante T con un conjunto de series; el panel repite esta evaluación con un step. En una ventana de 5m, el conjunto de muestras y rescates de series cambia con T. Si scraper toma una muestra cada 15s, una ventana de 5m tiene aproximadamente veinte muestras, pero retrasos, fallas y arranque pueden reducirlas. Si usas una ventana demasiado corta respecto al intervalo, rate devuelve ausencia o resultados ruidosos. Escoge ventanas que abarcan varios scrapes; no interpolar hechos que no se observaron. La serie tiene identidad por nombre+labels; el cambio de env o instance crea otra.

| Pregunta | Expresión orientativa | Interpretación y precaución |
|---|---|---|
| ¿Se puede leer target conocido? | up{job="aula-api",env="lab"} | 1 o 0 para scrape; no equivale a servicio disponible ni seguro |
| ¿Falta todo el job? | absent(up{job="aula-api",env="lab"}) | Un resultado 1 si no hay coincidencias; no descubre por sí lista de instances faltantes |
| ¿Cuántos targets reportan? | count by(job,env)(up{env="lab"}) | Conteo de series presentes; comparar inventario |
| ¿Cuántos scrape OK? | sum by(job)(up{env="lab"}) | Conteo up=1; no confundir con total esperado |
| ¿Cuántos errores por segundo? | sum by(job)(rate(aula_requests_total{outcome="error",env="lab"}[5m])) | Tasa, no número absoluto |
| ¿Volumen estimado hora? | sum(increase(aula_requests_total{env="lab"}[1h])) | Extrapolación counter; no conteo exacto de auditoría |
| ¿Reset de counter? | resets(aula_requests_total{env="lab"}[1h]) | Reset observado; reinicio correlacionar, no amenaza |
| ¿Pico RSS? | max_over_time(aula_rss_bytes{env="lab"}[30m]) | Máximo observado, no picos entre muestras |
| ¿Media gauge? | avg_over_time(aula_queue_depth{env="lab"}[15m]) | Media de muestras, no media temporal ponderada si irregular |
| ¿Qué series existen? | count by(job)(aula_requests_total{env="lab"}) | Número de series, no requests |
| ¿Tiempo último dato? | time() - timestamp(aula_queue_depth{env="lab"}) | Edad valor visible, serie stale puede desaparecer |
| ¿Saturación scrape? | scrape_duration_seconds{job="aula-api"} | Comparar con timeout/interval y error del job |

Las etiquetas by conservan dimensiones; no mezclar env. Para calcular ratio por job/entorno de forma correcta:

~~~promql
sum by(job,env)(rate(aula_requests_total{outcome="error",env="lab"}[5m]))
/
sum by(job,env)(rate(aula_requests_total{env="lab"}[5m]))
~~~

Prueba mental: instancia a tiene 2 errores de 10, instancia b 2 de 990. Media de ratios 10,101%; ratio global 4/1000=.4%. Si error serie no existe para a, no asumir cero, inicializar outcome conocido con valor cero al arrancar cada productor según librería. Si denominator cero, resultado inválido/NaN; separa volumen y detecta no-data. Regla de página debe exigir volumen apropiado si hipótesis es ratio de error. Sin embargo, para auditoría de acceso entre tenants una sola violación confirmada requiere atención, sin umbral de volumen.

### Matching de vectores

A = {(job=api,env=lab):.02,(job=db,env=lab):.01}, B = {(job=api,env=lab):.001,(job=db,env=lab):.005}. A/B produce 20 y 2 respectivamente. Si B agrega label objective, matching por defecto falla. Si hay dos B por job/entorno, una cardinalidad no compatible; elegir una política de objetivo explícita, no group_left a ciegas. Conserva unidad: error rate/total rate sin unidad, burn=ratio/presupuesto fraccional.

Ejemplo de burn en PromQL con dos ventanas, supuesto SLO .999; expresiones repetidas para claridad. No hay regla validada de motor para esto:
~~~promql
(
  sum(rate(aula_requests_total{outcome="error",env="lab"}[1h]))
  / sum(rate(aula_requests_total{env="lab"}[1h])) / 0.001 > 14.4
)
and
(
  sum(rate(aula_requests_total{outcome="error",env="lab"}[5m]))
  / sum(rate(aula_requests_total{env="lab"}[5m])) / 0.001 > 14.4
)
~~~
Ambas condiciones deben estar presentes. Agregar volume guard y missing telemetry rule por separado. Ventanas/umbral ejemplo SRE, no copy-paste prod. Si servicio nuevo no tiene 1h de muestras, evaluar calidad de cobertura. Si SLO=99,9% y 99% SLI, burn10; presupuesto 30d total 43,2 min sólo si time-based, para request-based contar malas.

### Histogramas y latencia

~~~promql
histogram_quantile(0.95,
  sum by(job,le)(rate(aula_duration_seconds_bucket{env="lab"}[5m])))
sum by(job)(rate(aula_duration_seconds_bucket{env="lab",le="0.3"}[5m]))
/
sum by(job)(rate(aula_duration_seconds_count{env="lab"}[5m]))
sum by(job)(rate(aula_duration_seconds_sum{env="lab"}[5m]))
/
sum by(job)(rate(aula_duration_seconds_count{env="lab"}[5m]))
~~~

Primera estimación p95, segunda fracción ≤300ms si bucket existe, tercera media ponderada. Son tres diferentes preguntas. Ejemplo: 2/100 fuera de 300 ms cumple objetivo 95% bueno, pero p99 puede ser muy lento. Si los límites difieren entre instancias, no combinar buckets sin revisar. Si p95 exacto interesa usa sistema de histogramas adecuado con error acotado. En logs individuales no almacenar todos tiempos con IDs de clientes sólo para el percentil: agrega en emisor.

### Infraestructura: consultas Node exporter de referencia

Estas métricas no existen en fixture y no se ejecutaron. Revisar labels reales por versión sin exponer topología:
~~~promql
100 * (1 - avg by(instance)(rate(node_cpu_seconds_total{mode="idle"}[5m])))
100 * (1 - node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)
100 * node_filesystem_avail_bytes{fstype!~"tmpfs|overlay"} / node_filesystem_size_bytes{fstype!~"tmpfs|overlay"}
100 * node_filesystem_files_free / node_filesystem_files
rate(node_network_receive_bytes_total[5m])
rate(node_disk_read_bytes_total[5m])
~~~
Primera no-idle, no CPU útil exclusivamente; si steal/iowait altos descomponer por mode. MemAvailable aproximado. Filesystem: matching device/mountpoint/fstype; no excluir indiscriminadamente overlay si es objetivo, seleccionar inventario; fs tamaño 0 produce inválido. Volumen bytes/s no latencia. Alza IO con DB wait y cola no demuestra causa pero orienta. Evitar pages por CPU pico si servicio sano; alertar síntomas y headroom para capacidad. FS crítico puede requerir alerta predictiva basada en tendencia y política de retención, no borrar automáticamente.

## 2. LogQL: consulta de registros y tasas

Los ejemplos requieren Loki con streams env=lab,service=api y contrato de aula. El pipeline json puede transformar atributos en etiquetas extraídas para consulta; no afirmar que se indexan. Limita rango y cantidad de resultados. Distingue selector indexado de filtro en contenido.

~~~logql
{env="lab",service="api"}
{env="lab",service="api"} |= "document.read"
{env="lab",service="api"} | json | action="document.read" | outcome="denied"
{env="lab",service="api"} | json | __error__!=""
sum by(service)(count_over_time({env="lab",service="api"} | json | outcome="denied" | __error__="" [5m]))
sum by(service)(rate({env="lab",service="api"} | json | outcome="denied" | __error__="" [5m]))
~~~

Consulta primera selecciona streams; segunda substring no regla exacta, tercera filtra campos, cuarta examina fallo parsing. Las dos métricas cuentan en ventana o tasa/s. Si 6 eventos válidos en 5m, rate de conteo conceptual = 6/300=.02/s, no 6/s. Si colector replay duplica 3, cuenta 9 sin dedup. Si evento tardío cae fuera de ventana, no aparece aunque se ingirió; el timestamp elegido en pipeline importa. Esquema controla outcome, evita resultados ambiguos. Si Loki retorna error de parse en query métrica, corrige etapa y contabiliza separados; filtrar __error__ no soluciona productor.

Para latencia en logs, campo tiempo como número, usar unwrap y función de agregación compatible; ejemplo hipotético que requiere evento con duration_ms (no fixture del curso):
~~~logql
quantile_over_time(0.95,{env="lab",service="api"} | json | unwrap duration_ms | __error__="" [5m]) by (service)
~~~
Cuantil derivado de logs muestreados/duplicados puede diferir de métricas de todas requests. Comprueba unidad, qué solicitudes llegan, timestamps y si evento final se emitió. No agregar por request_id o actor. Para conteo de eventos de seguridad evita filtrar sin tenant scope autenticado; proxy establece tenant. La cláusula service es filtro, no autorización.

## 3. Del panel al diagnóstico

Escenario A: p95 sube de 100 a 500 ms, media constante. Puede ser cola de pocos casos, histograma mal configurado, buckets incompatibles o muestra escasa. Primero volumen, bins y ventanas, después rutas/dependencias. Si p95=+Inf/último bucket por cola, ajustar buckets tras evidencia, no manipular escala. Escenario B: curva baja a cero y target ausente. Distingue cero real, null conectado gráficamente, serie no visible. Contrasta absent, inventario, query inspector y reachability sandbox. Escenario C: error ratio 0.2 pero total 5/s y 100% logs missing. No concluir sistema seguro. Revisa volumen/quality y fuente independiente.

## 4. Rúbrica de una consulta de producción (pendiente)

1. Pregunta medible, fuente autorizada y owner.
2. Dimensiones acotadas y no PII.
3. Unidad, ventana, step, reset, matching, denominador.
4. Casos normales, cero, ausencia, error, retraso y reinicio con test.
5. Costo/range/retención, autorización backend, notificación/runbook.
6. Verificar en staging con versión declarada, guardar salida redactada y comparar pronóstico.

No activar regla si no explica vacío, cardinalidad o distinción entre alerta y decisión de seguridad. Fuente: R713–R728 y R731–R741 en [referencias](../../../docs/referencias.md).
