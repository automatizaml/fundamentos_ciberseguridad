# Anexo I — Diseño práctico de observabilidad para VPS, por etapas

[Índice](../README.md). No es una instalación ni un despliegue real. Los presupuestos, carga y tamaños son escenarios didácticos, no recomendaciones comerciales. No aplicar configuraciones en sistemas existentes. El usuario puede decidir posteriormente qué laboratorio de staging preparar y dónde, con autorización, límites de costo y rollback.

## Etapa 1: un VPS Ubuntu con Compose

Supuesto: proxy Nginx, API, worker y PostgreSQL. La base no escucha públicamente; el proxy recibe 443; administración separada. El exporter de aplicación no se publica al Internet, lo lee sólo el monitor mediante red privada/loopback según despliegue. El agente lee fuentes explícitas minimizadas; no le montes /, docker.sock, claves SSH ni backup íntegro. Si monitor corre en mismo kernel, documenta el fallo compartido. Mantén límites de recursos del M22 y firewall efectivo M23.

Tabla de decisión inicial:

| Señal | Fuente | Cadencia / evaluación sugerida sólo aula | Destino | Alerta o investigación |
|---|---|---|---|---|
| Disponibilidad | sonda privada desde otro dominio | 30s | Prometheus/monitor independiente | 2m caída + ausencia separada |
| Volumen/error/latencia | app counters/histogram | 15s scrape | TSDB | burn ratio + volumen |
| Queue age | worker gauge | 15s | TSDB | supera objetivo de procesamiento |
| Disco/inode | Node exporter | 30s | TSDB | espacio/crecimiento crítico |
| Seguridad | app audit, auth, FIM | evento | SIEM o almacén audit separado | rule+triage |
| Debug operativo | stdout minimizado | evento con límites | Loki | consulta puntual, no guardar todo |
| Respaldo | job y restore ensayado | por operación y heartbeat | métricas + expediente | backup stale o restore failed |
| Salud monitor | canario end-to-end | 60s | destino independiente | ausencia según jitter |

Cadencias no universales. Si scrape 15s y hold2m, detección ocurre tras comenzar condición y evaluación; más latencia de group_wait/entrega. Si monitor down, aviso propio falla: destino independiente. Política crítica para auditoría de autorización sin muestreo, pero debug muestreado y limitado. El mismo evento puede alimentar análisis y auditoría con propósito separado, no duplicación no controlada.

## Etapa 2: separar evidencia del VPS

Segundo VPS o backend autorizado en otro dominio de fallo, con transporte autenticado. Identidad collector sólo escrituras; consulta operación y seguridad con roles separados. Certificados renovables, CA/fingerprint según política, validación hostname, clocks y expiry. Par TLS no sustituye identidad de aplicación ni tenant. El gateway no acepta tenant arbitrario del cliente; deriva autenticación y autoriza scope. No utilizar X-Scope-OrgID de un navegador como frontera.

Si enlace falla, cola acotada en disco separado. Supuestos: 50 eps, 600 bytes, dos horas, 216 MB crudos; buffer capacidad 500 MB permite margen parcial que debe medir I/O/overhead; no garantiza más tiempo. Al volver, producción 50/s, exportación 80/s: excedente 30/s, 360.000 eventos/30≈3h20min drenaje. El crecimiento de cola y edad más antigua alertan antes de límite. Si fuente no puede bloquear producción, clasificación explícita: eventos críticos con durable outbox y alerta, debug descartable con contador. No pérdidas silenciosas.

Qué demostrar en staging: rotación de archivo no salta líneas; reinicio lector conserva posición; entrega incierta puede reintentar sin duplicar alerta; atraso event-time no destruye cronología; descenso de contador visible en rate; se consulta sólo tenant permitido. El laboratorio SQLite demuestra sólo piezas. No provocar falla de proveedor real. Wazuh, Syslog TLS, Alloy y otros requieren versiones y tests separados.

## Etapa 3: detectar y responder

Para Firmatraza, no reenviar documento o URL temporal. Detección de decisión de autorización y cambios de política, no logs de contenido. Retención de registros depende de obligaciones/propósito, evaluar vigente; evidencia documental permanece independiente. Para Deepquery, depuración basada en traza de etapas con IDs opacos y resultados, no prompts. Para Odoo, query/cron/locks agregados, no nómina. La alerta tiene source, env, rule version, severity y enlaces sin secreto; ID de caso. Define rutas ticket vs page, horario de guardia y qué debe hacer operador. Incidente confirmado sólo con evidencia suficiente, no match.

Ejemplo hipotético: rollover de logs coincide con caída de eventos. El operador comprueba canario rojo, health agente verde, buffer crece. Hipótesis fallo entrega/posición, no ataque. Verifica ruta recepción, parser error o credenciales sin leer secretos, inspecciona evidencia sintética y hace plan de retest. Si requiere cambio producción, solicita procedimiento. Tras recuperación, reconcilia expected IDs, late y duplicate, evalúa huecos de auditoría y documenta.

## Etapa 4: capacidad y continuidad

Comparar 15s y 30s: 5.000 series generan 28,8M o 14,4M muestras/día. Cambiar intervalo reduce carga pero también resolución y afecta rate/alerting. Logs 100 eps × 500B ×30d=129,6GB bruto; si dos storage nodes y .4 compresión, 103,68GB, más índices/replay/backups. Los índices/chunks pueden tener overhead y retención real distinta; prueba con volumen de aula pequeño e inventario sin PII, no carga masiva. El mismo VPS puede sufrir disco lleno por logs antes de CPU. Reserva headroom, cuota por origen y señal de saturación.

Recovery: versiona configuración/consultas/reglas y dashboards sin secretos. Backup del storage de evidencia con acceso separado y restauración probada, no snapshot sólo. Verifica reglas con misma versión, dependencias, labels, datasource, scope/ACL y canal no real al restaurar. Comprueba destino de retención, residencia, permisos y custodia de evidencia. Monitorea estado de copia y fecha última restauración efectiva; si monitor principal caído, copia verificada por proceso independiente. No damos cifra de costo ni SLA de proveedor.

## Etapa 5: criterio para añadir Wazuh o SIEM

Si sólo necesitas disponibilidad y diagnóstico operacional, Prometheus/Grafana y logs minimizados pueden resolver gran parte sin SIEM completo. Para necesidad de correlación de auth, FIM, inventario/endpoint y casos, añade Wazuh/SIEM cuando tengas responsable, fuente, retención y ruta de respuesta. No instalar EDR/manager por catálogo. Separar indexer y dashboard con RBAC y permisos, probar agente en VM soportada. Limitar EPS y pruebas locales inocuas. No confundir match de una regla con validación de control preventivo. M25 profundiza SOC y EDR/XDR.
