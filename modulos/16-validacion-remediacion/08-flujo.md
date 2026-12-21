# 16.08 — Máquinas de estado y consistencia temporal

[Índice](README.md) · [Laboratorio G](laboratorios/G-flujo.md)

**Objetivo:** demostrar que una secuencia válida de negocio no puede reducirse a permisos aislados.

Una acción puede estar autorizada para un rol, pero no ser válida en el estado actual. Para un documento, la relación de transición define un grafo dirigido. En el ejercicio:

```mermaid
stateDiagram-v2
    [*] --> borrador
    borrador --> revision : enviar / autor propietario
    revision --> aprobado : aprobar / revisor distinto
    aprobado --> archivado : archivar / revisor distinto
```

No hay transición inversa, ni aprobación directa desde borrador. El estado es una condición del recurso, no una cadena de cliente que el servidor acepta por comodidad. `decidir` primero evalúa autorización, después comprueba versión. Devolver conflicto antes de comprobar permiso podría divulgar que un recurso existe y su estado ha cambiado. El controlador de aula usa 404 uniforme cuando no se autoriza.

## Control optimista

Cada documento tiene una versión entera que se incrementa al confirmar una transición. Si un revisor leyó v2 y otra operación modifica el documento, una aprobación con versión v2 no debe aplicarse a la versión posterior. El cliente puede pedir consultar de nuevo y decidir; no reenviar indefinidamente la misma acción como si la revisión antigua siguiera válida.

Formalmente, el UPDATE aplica cuando estado=s y versión=v y recurso=(tenant,id). Esta condición de compare-and-set verifica igualdad en la modificación, no solo en una lectura anterior. El modelo Python `decidir` compara expectativas y devuelve el nuevo estado; el repositorio persiste si la condición todavía coincide.

Un control de versión no es un bloqueo de seguridad ni prueba autorización. Puede existir una versión válida de una fila de otro tenant; por ello la política y ámbito se comprueban aparte. Tampoco representa una firma criptográfica: una versión puede alterarse si alguien tiene privilegio de modificación directa fuera del flujo controlado. En producción los cambios y eventos deben quedar bajo permisos apropiados.

## Concurrencia

El laboratorio usa una sola conexión secuencial. La segunda actualización condicional contra el estado anterior devuelve cero filas por el cambio confirmado previamente. Es evidencia del comportamiento de la condición SQL, no un ensayo de carrera simultánea, aislamiento entre conexiones, deadlocks ni alta carga. El siguiente laboratorio añade atomicidad del cambio y evento.

Si la API algún día utiliza HTTP, las precondiciones If-Match/ETag tienen semántica específica (incluido 412 en caso de precondición incumplida). El 409 del aula representa un conflicto de versión de negocio; no se afirma haber implementado If-Match.

**Actividad:** aplica la matriz a versión esperada 1, actual 2, estado revisión, actor BETO. Luego cambia actor a CLARA y predice por qué el orden de controles modifica el resultado visible. Prueba únicamente las funciones de aula.

Referencias: R257, R262, R265.
