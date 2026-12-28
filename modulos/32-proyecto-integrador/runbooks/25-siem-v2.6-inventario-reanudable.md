# Runbook 25 · Inventario de custodia reanudable, LAB32 v2.6 candidata

**Objetivo de la práctica.** Verificar que 129 lotes se pueden revisar en cinco páginas, interrumpir y reanudar una pasada, distinguir una cola agotada de una verificación satisfactoria y explicar el efecto de altas concurrentes. Solo VM Linux propia descartable con datos sintéticos. Producción en HOLD.

## Por qué hay tres controles

El [monitor rápido](23-siem-v2.5-vigilancia-custodia.md) inspecciona los cuatro lotes recientes. El [recibo anclado](24-siem-v2.5.1-auditoria-versiones.md) compara hasta 128 lotes contra una referencia bajo custodia independiente. El [recorrido 2.6](../app/custody_sweep.py) distribuye la inspección de ambas réplicas de los lotes SQL comprometidos en varias ejecuciones. Conserva localmente la primera observación válida de cada lote. Los tres controles son complementarios.

Una empresa con altas frecuentes puede recibir nuevos lotes antes de finalizar la lectura de los antiguos. Si cada paso volviera a empezar por los más recientes, algunas evidencias quedarían fuera para siempre. Por eso el objetivo de cada ciclo se fija al inicio y cada lote tiene una sola posición. Las altas observadas después quedan en deferred hasta el siguiente ciclo. Una baja o cambio de etiqueta de un lote conocido bloquea el avance. Cada página tiene su propia transacción. La cobertura describe observaciones acumuladas y no garantiza simultaneidad.

## Algoritmo y coste

1. Validar empresa, almacenamiento, generación de clave, coherencia de contadores y etiquetas previamente registradas. La primera pasada sigue el orden de compromiso y desempata por identificador.
2. En ciclos sucesivos ordenar por el vencimiento más próximo entre ambas réplicas. Los lotes sin fecha se incorporan después de las fechas conocidas. Mantener el orden hasta terminar la cola para evitar que una alerta consuma todas las páginas.
3. Leer de 1 a 32 lotes, cuatro por defecto. El [verificador común](../app/resilience.py) comprueba cada réplica y los localizadores. Para cada lote conservar la huella del par ordenado de versiones y las dos fechas de retención. Una extensión se admite, una reducción o versión distinta produce HOLD.
4. Un fallo de réplica queda pendiente hasta una observación válida en otro ciclo. La cola sigue avanzando. Un fallo estructural interrumpe el paso y conserva el último archivo válido. Una caída antes del reemplazo puede repetir lecturas. Nunca se escribe en S3.
5. Guardar el estado por empresa con autenticación local, bloqueo cooperativo de directorio y reemplazo atómico. El directorio debe ser privado, de confianza y separado de base, claves y métricas. Una copia anterior válida puede reproducirse si se controla el almacenamiento local. No hay ancla externa del progreso ni detección de objetos huérfanos en S3.

El límite por página afecta a las verificaciones de objetos. El manifiesto SQL y el archivo de progreso se procesan completos en cada paso, con coste lineal y ordenamiento al inicio de ciclo. El archivo tiene un límite de 64 MiB. La prueba de 129 lotes no establece rendimiento a capacidad máxima.

## Ejecución local

Preparar el entorno del runbook 23 con SQLite y credenciales de lectura. Ejecutar desde el módulo como usuario sin privilegios. Usar un directorio nuevo por empresa para permitir ejecuciones simultáneas. El siguiente ejemplo usa Bash.

```bash
mkdir -m 700 .sweep-a
args=(--dir .lab32-custodia --progress .sweep-a --tenant lab-a --size 4 --authorized-disposable-linux-vm)
python -m app.custody_sweep init "${args[@]}"
python -m app.custody_sweep status "${args[@]}"
python -m app.custody_sweep step "${args[@]}"
```

init procesa la primera página una sola vez. Programar solo step con un temporizador externo. status evalúa la última observación guardada sin leer objetos. Requiere la configuración local. Si se pierde el archivo, detener y reconciliar con los recibos independientes antes de decidir una nueva inicialización. No borrar el progreso para silenciar alertas.

## Interpretación y respuesta

| Estado | Acción |
|---|---|
| COMPLETE, código 0 | Comprobar verified igual a target y registrar duración. La siguiente ejecución comienza un nuevo ciclo. |
| PARTIAL, código 2 | Continuar. Vigilar que remaining disminuya. |
| REVIEW o EMPTY, código 2 | Revisar altas diferidas, pendientes o ausencia de lotes. |
| EXPIRING, código 2 | Revisar de inmediato la menor retención conocida, de seis horas o menos. No se renueva automáticamente. |
| STALE u OVERDUE, código 2 | Revisar temporizador, latencia y tamaño. El progreso supera 180 segundos sin actualización o el ciclo supera una hora. |
| HOLD, código 1 | Preservar evidencia y revisar el último error, permisos, réplicas y versiones antes de tomar decisiones. |

Usar los campos stale y overdue aunque prevalezca HOLD. El campo last_complete indica el fin de la última cobertura sin fallos de lectura, incluso si había advertencias. Un error del proceso, ausencia de JSON o timeout exige alerta independiente. Un status anterior favorable no cancela un error posterior. La salida agregada se entrega al invocante. No hay envío automático al SOC ni reglas Prometheus específicas de 2.6.

**Ejercicio de capacidad.** Con 129 lotes y páginas de 32 se requieren cinco pasos. Los valores sucesivos de verified deben ser 32, 64, 96, 128 y 129 si ambas copias responden. A un paso por minuto hay cuatro intervalos entre el primero y el último, más el tiempo de ejecución final. Con 2.000 lotes y el mismo tamaño se requieren 63 pasos. Ese intervalo ya excede la meta de una hora. Medir primero los tiempos reales antes de reducir el intervalo. No solapar pasos en el mismo directorio.

## Reproducción de pruebas

```bash
python -m unittest -v tests.test_custody_sweep
```

[Casos automatizados](../tests/test_custody_sweep.py) con SQLite y discos reales, metadatos S3 simulados. Revisar especialmente la caída antes del reemplazo, el cambio de versión con bytes idénticos, el fallo que persiste entre ciclos, la segunda empresa vacía y las altas durante la pasada.

**Aceptación nativa pendiente.** En los dos entornos aislados de [runbook 22](22-siem-v2.4-resiliencia-criptografica-pitr.md), usar las siguientes variantes en instalaciones desechables independientes. Estos comandos crean datos de prueba y ejecutan el ensayo de recuperación. Nunca apuntar a infraestructura operativa.

```bash
python -m app.custody_native --resilience --authorized-disposable-linux-vm
python -m app.custody_native --pg-stage --resilience --authorized-disposable-linux-vm
```

La extensión de [aceptación nativa](../app/resilience_native.py) debe entregar sweep_resume_and_drift igual a true. Exige terminar ambas empresas con páginas unitarias y, tras la sustitución sintética ya prevista por el laboratorio, observar HOLD en lab-a y COMPLETE en lab-b. PostgreSQL usa el núcleo con el rol del laboratorio. La CLI de recorrido sigue limitada a SQLite.
