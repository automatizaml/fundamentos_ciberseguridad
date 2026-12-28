# Runbook 26 · Operación e incidentes de custodia, LAB32 v2.7 candidata

**Objetivo.** Programar una página por empresa, comprobar que una falla aislada genera un solo caso, reconocerlo y observar su cierre tras una pasada completa. Solo para la VM Linux propia descartable, sin privilegios y con datos sintéticos de los [recorridos v2.6](25-siem-v2.6-inventario-reanudable.md). Producción en HOLD.

## 1. Separación de funciones

El [operador](../app/custody_ops.py) toma un bloqueo cooperativo y procesa lab-a y lab-b secuencialmente. Una página por empresa, hasta cuatro lotes por página. Si una carpeta falta o una lectura falla, la otra empresa conserva su resultado. No se crea una nueva referencia automáticamente. Un fallo de apertura de la configuración genera HOLD para ambas.

El libro privado incidents.json guarda casos activos y los últimos 100 cambios, con horas Unix UTC. El [exportador](../app/custody_metrics.py) solo lee archivos agregados. La ruta /metrics del puerto local 9472 sigue sirviendo la muestra rápida del [runbook 23](23-siem-v2.5-vigilancia-custodia.md) y añade métricas sweep. La muestra rápida tiene su propio ciclo. El temporizador nuevo ejecuta solo el recorrido largo.

El tablero resume todas las empresas. Para consultar el detalle usar list en la VM. El libro se guarda de forma atómica, con permisos privados y sin autenticación independiente. No es una bitácora inmutable. El progreso, libro y resumen se reemplazan por separado. Si se interrumpe el proceso, supervisar también el estado del servicio y reconciliar el libro con los recorridos. Dos observaciones consecutivas pueden omitir una incidencia transitoria.

## 2. Preparar el operador

Desde la carpeta del módulo con el entorno virtual activo. Usar directorios privados separados y rutas de confianza. Los ejemplos presuponen una instalación nueva de la parte operativa. Si ya existe un libro, conservarlo y omitir init. Nunca ejecutar dos programadores sobre los mismos recorridos.

```bash
mkdir -m 700 .ops
# Crear la carpeta de métricas únicamente si todavía no existe.
test -d .lab32-custody-metrics || mkdir -m 700 .lab32-custody-metrics
ops=(--work .ops --authorized-disposable-linux-vm)
python -m app.custody_ops init "${ops[@]}"
```

**Si ya se ejecutó la 2.6**, conservar sus dos carpetas de progreso. Añadir a run y a ExecStart las opciones siguientes, ajustadas a las rutas reales. Ambas deben estar fuera de .ops, de la base y del directorio de métricas.

```bash
progress=(--progress-a .sweep-a --progress-b .sweep-b)
```

**Solo para un laboratorio nuevo**, sin progreso previo y con ambas políticas activas, usar el siguiente bloque en lugar del anterior.

```bash
progress=()
for tenant in lab-a lab-b
do
  mkdir -m 700 ".ops/$tenant" || break
  python -m app.custody_sweep init --dir .lab32-custodia --tenant "$tenant" \
    --progress ".ops/$tenant" --authorized-disposable-linux-vm
done
```

Revisar ambas respuestas de inicialización según el runbook 25 antes de programar. EMPTY requiere comprobar por qué no hay evidencias. Ejecutar una ronda manual y consultar los casos.

```bash
python -m app.custody_ops run "${ops[@]}" "${progress[@]}" \
  --dir .lab32-custodia --metrics-dir .lab32-custody-metrics
python -m app.custody_ops list "${ops[@]}"
```

run devuelve 0 si publicó sin incidentes críticos, 3 si publicó con incidentes críticos, 1 ante error operativo y 2 por sintaxis de argumentos. Un 0 puede incluir advertencias. La ausencia de respuesta válida exige revisar el servicio.

## 3. Gestionar un caso

| Observación | Comportamiento |
|---|---|
| HOLD, STALE u OVERDUE | Abrir o actualizar un caso crítico por empresa. |
| EMPTY, REVIEW o EXPIRING | Abrir o actualizar una advertencia. |
| Misma causa | Conservar identificador y reconocimiento sin duplicar. |
| Cambio de causa | Registrar CHANGED y exigir nuevo reconocimiento. |
| PARTIAL | Conservar el caso previo hasta obtener evidencia suficiente. |
| COMPLETE | Registrar RESOLVED y retirar el caso de la lista activa. |

Si list muestra el caso 1 con motivo HOLD, registrar la recepción así, reemplazando ambos valores por los observados.

```bash
python -m app.custody_ops ack "${ops[@]}" --id 1 --reason HOLD
python -m app.custody_ops list "${ops[@]}"
```

ACK no silencia Alertmanager ni repara la evidencia. El tablero refleja el reconocimiento en la siguiente ronda publicada. Si cambió el motivo o el caso fue cerrado, volver a consultar. No se identifica a distintos operadores bajo el mismo usuario del sistema.

## 4. Programación opcional con systemd de usuario

Revisar [servicio](../infra/observabilidad/lab32-sweep.service) y [temporizador](../infra/observabilidad/lab32-sweep.timer). Presuponen el módulo en ~/lab32 y Python en ~/lab32/.venv/bin/python. Adaptar las rutas en una copia local, incluyendo las opciones de progreso cuando corresponda. El intervalo es de 60 segundos desde la finalización, con límite de 120 segundos por ronda. Reservar margen antes del vencimiento de métricas a los 180 segundos. El servicio acepta el código 3 como ronda publicada y conserva la señal crítica en métricas.

```bash
mkdir -p ~/.config/systemd/user
cp -n infra/observabilidad/lab32-sweep.{service,timer} ~/.config/systemd/user/
# Revisar y adaptar las copias antes de continuar.
systemd-analyze --user verify ~/.config/systemd/user/lab32-sweep.{service,timer}
systemctl --user daemon-reload
systemctl --user enable --now lab32-sweep.timer
systemctl --user list-timers lab32-sweep.timer
journalctl --user -u lab32-sweep.service -n 20
```

Para detener la programación usar `systemctl --user disable --now lab32-sweep.timer`. Esperar el fin de cualquier ronda que ya empezó. Verificar la disponibilidad de la sesión de usuario tras reiniciar la VM.

## 5. Métricas, tablero y notificaciones de laboratorio

Ejecutar el exportador del runbook 23 con el código actualizado y el mismo directorio de métricas. Si ya está activo no iniciar una segunda copia. Comprobar la salida con `curl --fail http://127.0.0.1:9472/metrics`. Un resumen ausente, corrupto, futuro o de más de 180 segundos solo publica sweep_fresh 0 para esta familia. Si falta una empresa se omiten los totales de cobertura. El panel de porcentaje cubre la pasada en curso y puede disminuir al comenzar otra.

Iniciar el [sumidero local](../app/custody_sink.py) en otra terminal desde el módulo. Acepta únicamente tráfico en loopback. Descarta contenido y registra marcadores de recepción. El receptor SMTP acepta el par fijo de direcciones de laboratorio y no reenvía. El receptor HTTP confirma transporte, sin validar el contenido de la alerta.

```bash
python -m app.custody_sink --authorized-disposable-linux-vm
```

En una VM aislada con los binarios ya disponibles, desde infra/observabilidad, comprobar primero los archivos. Usar instancias independientes con puertos libres y almacenamiento descartable. Iniciar cada servidor en su propia terminal.

```bash
promtool check config prometheus-sweep.yml
promtool test rules test-sweep.yml
amtool check-config alertmanager-sweep.yml
alertmanager --config.file=alertmanager-sweep.yml --web.listen-address=127.0.0.1:9093 \
  --cluster.listen-address= --storage.path=.alertmanager-lab
prometheus --config.file=prometheus-sweep.yml --web.listen-address=127.0.0.1:9090 \
  --storage.tsdb.path=.prometheus-lab
```

Importar [grafana-sweep.json](../infra/observabilidad/grafana-sweep.json) en Grafana local y seleccionar el origen Prometheus de esta VM. La configuración es independiente de las siete reglas de la muestra rápida. Los canales SMTP y webhook están dirigidos exclusivamente a 127.0.0.1. No usar destinatarios reales. Las [tres reglas](../infra/observabilidad/rules-sweep.yml) cubren falta de observación durante dos minutos, incidentes críticos y advertencias. Si el proceso deja de actualizar el archivo, sumar el plazo de frescura y los intervalos de evaluación. Los avisos agregados pueden agrupar varios casos.

## 6. Ensayo y aceptación

```bash
python -m unittest -v tests.test_custody_ops tests.test_custody_sink
```

1. Comprobar en [las pruebas operativas](../tests/test_custody_ops.py) que un fallo de réplica abre un caso y que la recuperación lo resuelve. Repetir la misma causa tras ACK debe mantener el reconocimiento.
2. Verificar que la [prueba de transporte](../tests/test_custody_sink.py) usa puertos efímeros y descarta el contenido. Un destinatario ajeno al par sintético debe recibir rechazo.
3. En el ensayo nativo, detener únicamente el temporizador propio y esperar la alerta por falta de observación. Confirmar en el sumidero LAB32_SMTP_RECEIVED y LAB32_WEBHOOK_RECEIVED. Reanudar el temporizador y verificar la recuperación en Grafana y Alertmanager.

El punto 3, la evaluación nativa de reglas y la ejecución periódica con systemd quedan pendientes hasta disponer del laboratorio completo. Los ensayos Python individuales no certifican la entrega de extremo a extremo. Producción en HOLD.
