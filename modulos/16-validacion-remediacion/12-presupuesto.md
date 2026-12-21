# 16.12 — Límites de consumo y disponibilidad verificable

[Índice](README.md) · [Laboratorio K](laboratorios/K-cuotas.md)

**Objetivo:** entender qué significa imponer un presupuesto de recursos per tenant sin realizar pruebas de carga.

Un límite global protege parcialmente un servicio, pero puede permitir que un consumidor agote capacidad de otros. Un presupuesto por tenant separa consumo, aunque no garantiza que el total del sistema pueda sostener todos los presupuestos. Las unidades deben corresponder al recurso: número de documentos, bytes, tareas simultáneas, tiempo de CPU o coste estimado. No sumar unidades incompatibles.

El modelo Presupuesto utiliza un reloj lógico entero en segundos, consumo y ventana fija. Sea W la duración de ventana y L el máximo, k=floor(t/W) identifica el periodo. Para cada tenant se mantiene periodo y consumo n. Si el periodo cambia se reinicia n. Una acción de costo c se admite si 1≤c≤L y n+c≤L; si no se admite, no consume saldo adicional. Se rechaza un reloj que retrocede. El reloj es suministrado internamente en un ensayo, no por la solicitud de un usuario real.

```text
L=3, W=10
A, t=0, costo=2 -> permitido; saldo 1
A, t=1, costo=2 -> denegado; saldo 1
B, t=1, costo=2 -> permitido; saldo 1
A, t=10, costo=2 -> periodo nuevo; saldo 1
```

Los límites de frontera tienen consecuencias: una ventana fija admite consumo al final de una ventana y nuevamente al principio de la siguiente. No equivale a un límite deslizante ni a un token bucket. El modelo enseña el invariante local, no una arquitectura de resiliencia completa; no se mide tasa de solicitudes, no se genera tráfico ni se realizan ensayos de agotamiento.

## Equidad y concurrencia

En un servicio real varios workers pueden ver saldo disponible simultáneamente. Una lectura y una escritura sin operación atómica no bastan para garantizar el máximo. Se requiere mecanismo de coordinación adecuado, expiración, límites de cardinalidad y tratamiento de fallos. El diccionario local de aula no coordina procesos ni limita cantidad de tenants; el orden cronológico global es una simplificación que permite reproducir casos. Un reloj monotónico local de un proceso no se comparte directamente entre hosts.

No usar una cuota como autorización de contenido: estar por debajo del límite no otorga permiso. Si el sistema de presupuesto falla, diseñar qué operaciones se detienen y cuáles tienen una degradación explícita compatible con requisitos de disponibilidad. Métricas apropiadas: solicitudes limitadas por tenant, coste consumido, capacidad reservada, errores del coordinador, colas y latencia. Aquí solo se observan saldo y decisión.

**Actividad:** define costo abstracto para procesar un documento de aula. Comprueba la frontera de ventana y saldo; explica cómo se mediría el cumplimiento en un modelo distribuido sin inferirlo de la ejecución secuencial.

Referencias: R255, R256, R258.
