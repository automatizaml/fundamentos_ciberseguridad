# Runbook 24 · Auditoría periódica de versiones y retención

LAB32 v2.5.1 candidata. Solo para VM Linux propia descartable, usuario sin privilegios, datos sintéticos y dos réplicas de lectura configuradas según el [runbook 23](23-siem-v2.5-vigilancia-custodia.md). Producción en HOLD.

## Qué comprueba

Supón cinco lotes comprometidos. El monitor rápido observa los cuatro más recientes. En el quinto, una réplica devuelve los mismos bytes con otra versión. El contenido sigue siendo legible y su digest coincide. ¿Se conserva la identidad de la evidencia que observó el custodio? Para responder hay que comparar la versión de cada copia con una observación anterior de esa misma copia.

[El auditor](../app/custody_audit.py) reutiliza [report, parse y compare](../app/resilience.py). Verifica el ancla externa del recibo y su autenticación local, obtiene otro informe completo dentro de una transacción de lectura por empresa y exige continuidad de empresa, almacenamiento, tiempo, lotes, filas, generación, digest, tamaños y versiones. Acepta ampliar la retención de una misma versión. No modifica las réplicas. El límite es de 128 lotes comprometidos en SQL y 1 MiB por recibo. No enumera objetos huérfanos ni versiones intermedias en el bucket.

## Preparar la referencia una vez

Desde la carpeta del módulo, con la configuración SQLite de laboratorio y lotes ya archivados. Usar rutas de confianza. El directorio de recibos debe estar separado del directorio de métricas y de la base. La salida de captura es un ancla SHA-256 que se debe conservar en un registro independiente del custodio. No enviarla a logs compartidos.

```bash
mkdir -m 700 .recibos-01
python -m app.custody_audit capture --dir .lab32-custodia \
  --receipts .recibos-01 --tenant lab-a --authorized-disposable-linux-vm
```

La captura exige al menos un lote, ambas copias saludables, sin vencimiento próximo ni eventos pendientes. Crea lab-a.receipt con acceso privado y exclusivo. Un segundo intento sobre el mismo nombre falla. Ante interrupción sin ancla confirmada, preservar el archivo y repetir en un directorio nuevo tras revisar el incidente. Repetir por separado para lab-b cuando esté activa.

## Verificar desde un temporizador externo

Ejemplo para Bash. La variable ANCLA_CUSTODIO apunta a un archivo independiente con el valor original de 64 caracteres hexadecimales y salto de línea opcional. El ejecutor debe tener permiso de lectura. Nunca recalcularlo desde el recibo que se está validando.

```bash
timeout 120s python -m app.custody_audit check --dir .lab32-custodia \
  --receipts .recibos-01 --tenant lab-a --authorized-disposable-linux-vm \
  < "${ANCLA_CUSTODIO:?Falta la ruta del ancla}"
```

Como ensayo, ejecutar cada hora sin solapamiento y medir duración. Supervisar también la ausencia de resultados. El presupuesto de 120 segundos es ilustrativo. La CLI no instala temporizadores ni publica estas señales en Prometheus.

| Salida de check | Acción del operador |
|---|---|
| 0 MATCH | Registrar coincidencia con la referencia en esta ronda. |
| 2 REVIEW | Investigar pendientes, retención próxima a vencer o incorporaciones. Los lotes nuevos carecen de referencia previa. |
| 1 HOLD | Conservar evidencia. Revisar permisos, ancla, disponibilidad, cobertura y continuidad de versiones. No sustituir la referencia automáticamente. |
| Sin marcador válido, error de invocación o timeout | Tratar como verificación fallida, incluso si el intérprete devuelve 2 por argumentos incorrectos. |

Si existen lotes nuevos, revisar su origen y aprobar explícitamente una referencia nueva en otro directorio. Mantener la anterior y su ancla. El mecanismo presupone un custodio que entrega la referencia vigente. No protege por sí solo contra la sustitución conjunta de recibo y ancla, ni certifica el estado anterior a la primera captura.

## Práctica reproducible

```bash
python -m unittest -v tests.test_custody_audit
```

En [las pruebas](../tests/test_custody_audit.py), localizar test_oldest_batch_outside_sample. Comprobar que el quinto lote queda fuera de las cuatro lecturas y que cambiar solo su versión provoca HOLD en la revisión completa. Como ejercicio, ampliar la retención sin cambiar de versión. Se espera MATCH porque permanece la identidad y se extiende la protección. Reducirla un segundo debe producir HOLD aun cuando falten muchas horas para vencer.

SQLite y discos reales con metadatos de réplicas simulados. La prueba sustituye la apertura de la configuración S3. Quedan pendientes S3 y PostgreSQL nativos, paginación, registro independiente contra retrocesos y entrega de alertas.
