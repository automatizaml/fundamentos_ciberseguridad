# 30 · Observabilidad: métricas, logs, trazas y privacidad

Logs narran eventos; métricas agregan observaciones en series; trazas correlacionan pasos. La aplicación genera contadores de requests por clase 2xx/3xx/4xx/5xx y suma de duración en segundos, sin atributos de usuario, doc, tenant o ruta dinámica. No hay histogramas ni p95 medido; de suma y contador sólo obtenemos media, no percentil. Las series viven en proceso, reinicios reinician contador; Prometheus rate maneja resets bajo supuestos.

La ruta /metrics se expone al monitor privado; edge la bloquea en candidato. No publicar métricas en Internet: pueden revelar salud, volumen y cambios de estado. Prometheus config scrape cada 15s y reglas de caída y 5xx; no se ejecutó promtool ni servidor aquí. El healthcheck de API consulta /ready, distinto de /live; liveness no prueba DB ni estado de restore.

El logger de edge usa método, estado y duración, pero logs de error/runtimes podrían incluir URI u otros detalles: inspeccionar en staging antes de permitir datos reales. No registrar Authorization, DSN, cookies, password ni cuerpo. Implementar correlación aleatoria interna y política de retención, acceso y redacción. SIEM recibe eventos mínimos y no decide automáticamente incidente o bloqueo.

Medir cardinalidad cerrada, sampleo y costo de almacenamiento. A nivel negocio, tasa de creación, fallos de entrega (cuando se implemente), age de cola, recuperación y freshness de backups. Definir SLI con denominador, ventana y exclusiones, no confundir scrape up con servicio disponible.
