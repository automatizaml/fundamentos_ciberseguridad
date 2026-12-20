# 09. Preflight, presupuesto de ejecución y criterios de parada

## Objetivos

Construir una barrera antes de ejecutar, contabilizar intentos, modelar concurrencia y tiempo, aplicar parada enclavada y diseñar recuperación. No se ejecutan cargas ni se prueba disponibilidad de sistemas ajenos.

## 1. Preflight como prueba del evaluador

Una evaluación puede dañar un sistema sin descubrir una debilidad: generar ruido, llenar almacenamiento, activar notificaciones, bloquear cuentas o modificar estados. Por ello la primera comprobación es de seguridad de la propia evaluación. Verificar:

- Documento y revisión vigente, actor y método exactos.
- Ambiente identificado independientemente, datos sintéticos, backups/snapshot y autorización de recuperación.
- Versiones de harness y objeto; no se pasan secretos ni destinos externos por parámetros.
- Salud de referencia y canal de emergencia disponible.
- Límites de acción, tiempo, concurrencia y tamaño de datos.
- Limpieza, circulación de evidencias y stop del responsable.
- Dependencias ajenas excluidas. Ninguna resolución de nombre o redirección amplía alcance.

Un preflight válido es condición necesaria pero no suficiente, pues el entorno puede cambiar entre decisión y acción (TOCTOU). En producción se necesitarían mecanismos de aislamiento, autorización y monitoreo que se apliquen durante ejecución, además de verificación de identidad y versión. Una comprobación simbólica de Python no garantiza aislamiento de procesos.

## 2. Presupuesto cuantitativo

Supón una ventana de ejercicio de 15 minutos, cuota total de 30 pasos lógicos, concurrencia máxima 1 y tiempo por paso de hasta 2 s. Son límites de planificación, no un permiso para realizar carga. Un presupuesto aritmético permite estimar tiempo: si cada paso realmente ocupa 2 s, 30*2=60 s de duración activa máxima bajo el modelo secuencial. El tiempo de preparación, registro, pausas, errores y recuperación se suma. Si el límite de reloj llega antes, se bloquean nuevos pasos. No calcular una tasa de impactos potenciales y usarla como autorización.

El caso de aula HTTP limita a tres solicitudes por versión, cada una a host y puerto propios con timeout. No recibe una lista de destinos. No se debe transformar el programa en herramienta de envío masivo. Los otros scripts son offline y su cuota es exclusivamente un contador simulado.

La cuota consume reserva antes de acción. Si el intento falla, ya consumió presupuesto: el impacto puede haber ocurrido antes de respuesta. Un retry no es gratis. Asegurar atómicamente usadas y activas con un lock; si dos hilos leen el mismo contador y luego escriben, podrían reservar ambos por carrera. Liberar concurrencia al terminar, no retroceder contador total. Una cola pendiente no da autorización a ejecutarla fuera de ventana.

## 3. Tiempo civil y monotónico

Tiempo de calendario con zona se usa para ventana autorizada, auditoría, reporting y correlación. El reloj monotónico (p. ej. time.monotonic en Python) sirve para medir duración y deadline interno, no se convierte a fecha y no debe compararse entre máquinas. Puede cambiar la hora de pared por NTP, DST o ajustes administrativos. Disponer de ambas referencias y documentar incertidumbre. El modelo Guardia usa valores monotónicos inyectados, con inicio y fin en la misma escala; un retroceso enclava parada. No afirmar que verifica tiempo confiable.

## 4. Parada y control de concurrencia

```mermaid
flowchart TD
 A[Solicitar reserva] --> B{Parada activa}
 B -- Sí --> X[Rechazar]
 B -- No --> C{Alcance, salud, reloj y cuota}
 C -- No --> D[Enclavar parada]
 C -- Sí --> E{Concurrencia disponible}
 E -- No --> X
 E -- Sí --> F[Consumir cuota y reservar]
 F --> G[Ejecutar solo paso fijo del plan]
 G --> H[Liberar recurso]
 D --> X
```

[Guardia](codigo/presupuesto.py) separa cuota total de concurrencia. Un límite de concurrencia ocupado rechaza esa reserva sin enclavar una parada global; una latencia fuera de umbral o falta de alcance detiene. Rechaza valores no finitos. El lock protege el estado en un proceso; no coordina varios procesos o nodos. Los indicadores de salud son argumentos de aula, no telemetría verificable. Las entradas válidas se suponen numéricas y tipadas; no se acepta entrada web. Si se necesitara un servicio de evaluación real se requeriría un presupuesto compartido transaccional y gestión de cancelación.

Este código no ejecuta acciones, solo decide sobre reservas. Reservar una acción simbólica no autoriza nada en el mundo real. Una parada no termina un trabajo en curso: el harness debe tener cierre/timeout y reversión segura. Si se supera el umbral, conservar solo evidencias no sensibles y parar; no continuar por curiosidad.

## 5. Recuperar sin destruir evidencia

Un plan de recuperación lista recursos propios creados, su identificador, dependencia y responsable. Si el laboratorio es una instancia local desechable, cerrarla y eliminar temporales propios; no borrar logs, archivos ni snapshots ajenos. La ausencia de secretos permite minimizar retención. Una incidencia real requiere mantener evidencia según política de respuesta, no limpiarla por defecto. El ejercicio offline no realiza rollback de sistemas reales. En el laboratorio SQLite, cerrar la conexión libera una base en memoria, sin prometer borrado forense.

**Práctica:** [Laboratorio G](laboratorios/G-presupuesto.md). Reserva con límites fijos, verifica concurrencia y parada enclavada. Diseña un criterio de reanudación por nueva versión aprobada. [Siguiente](10-evidencia.md).
