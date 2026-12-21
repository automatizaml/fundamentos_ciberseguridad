# 16.09 — Atomicidad: corregir una operación sin dejar estado huérfano

[Índice](README.md) · [Laboratorio H](laboratorios/H-app.md)

**Objetivo:** demostrar consistencia e integridad de una transacción ante un fallo intermedio.

El portal aplica una transición y registra un evento. Si ambas acciones se realizan de forma independiente y la segunda falla, un documento podría cambiar sin la evidencia correspondiente. Si el evento se registra primero de manera independiente, puede afirmar una modificación que nunca se confirmó. El laboratorio coloca ambas escrituras en la misma transacción SQLite.

```mermaid
sequenceDiagram
    participant P as Portal
    participant B as SQLite memoria
    P->>B: BEGIN IMMEDIATE
    P->>B: SELECT (tenant, id)
    P->>P: aplicar política y versión
    P->>B: UPDATE condicionado
    alt sin fallo
        P->>B: INSERT evento
        P->>B: COMMIT
        P-->>P: devolver resultado
    else fallo de aula
        P->>B: ROLLBACK
        P-->>P: 503 temporal
    end
```

La configuración isolation_level=None activa el manejo explícito de transacciones del driver en su modo legado de Python 3.12. Se declara BEGIN IMMEDIATE, que inicia una transacción de escritura; una excepción antes de COMMIT conduce a ROLLBACK si sigue abierta. Se devuelve la respuesta solo al salir del with, cuando ya se completó la lógica del contexto. Un error al confirmar no se convierte silenciosamente en éxito. El programa transforma exclusivamente la excepción FalloAula a 503. Errores SQL inesperados se propagan; haría falta una capa de manejo y observabilidad real antes de desplegar.

## Caso de recuperación real en memoria

A/D-1 empieza borrador, versión 1. ANA lo envía a revisión v2. BETO solicita aprobación v2. El parámetro interno fallo_aula provoca una excepción inocua justo después del UPDATE y antes del INSERT de evento. Se observa 503, mismo estado de filas y misma lista de eventos. La siguiente aprobación con v2 funciona y produce aprobado v3 más un evento.

| Antes | Intento | Respuesta | Después |
|---|---|---|---|
| revisión v2 | aprobación con fallo simulado | 503 | revisión v2 |
| revisión v2 | aprobación legítima | 200 | aprobado v3 |

El test contrasta la totalidad de las filas y eventos anteriores, no el mensaje de error. Un indicador externo de falla puede registrarse en un canal confiable separado en un sistema real; en esta transacción no queda evento de éxito fantasma. Este ejemplo no demuestra persistencia a disco, recuperación tras apagón ni atomicidad con correo, cola o almacenamiento de objetos.

## Patrón de salida transaccional

Si la operación debe publicar notificaciones, una alternativa es registrar el hecho y una tarea de salida en la misma transacción, luego procesarla de forma idempotente. No intentar envolver una llamada arbitraria a otro sistema en la transacción SQL como si compartiera su confirmación. Confirmación de terceros, duplicados, recuperación y orden requieren un diseño independiente.

**Práctica:** usa el laboratorio H para observar el estado antes y después de la falla. Comprueba que no queda una transacción abierta. Explica qué ocurriría si los eventos fueran enviados fuera del motor, y qué faltaría en el oráculo.

Referencias: R261, R262, R255.
