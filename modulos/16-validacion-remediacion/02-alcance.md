# 16.02 — Alcance, ventana y condiciones de detención

[Índice](README.md) · [Laboratorio A](laboratorios/A-alcance.md)

**Objetivo:** convertir un permiso abstracto en una condición de evaluación comprobable.

La autorización tiene dimensiones independientes: propietario del activo, sistema y revisión, identidad del evaluador, técnica autorizada, hora de inicio y fin, límites de datos, contactos y procedimiento de detención. «Tengo acceso» no demuestra autorización para ejecutar un ensayo. Incluso en una misma infraestructura puede autorizarse un tenant de pruebas pero no el resto; un permiso de lectura no permite simular una restauración.

El modelo Alcance fija exclusivamente el objeto simbólico portal-documental-lab y una revisión. Las operaciones permitidas pertenecen a un conjunto cerrado. Antes de iniciar compara la aprobación booleana, los límites, la pertenencia de la actividad al conjunto y la identidad del objeto. No utiliza IP, scanner ni credenciales. Es una compuerta de ejercicio, no un documento legal ni un motor de autorización de producción.

## Límites temporales

Usamos el intervalo semiabierto [desde,hasta). Es útil porque dos ventanas adyacentes no comparten un instante: si la primera termina a las 13:00 y la siguiente empieza a las 13:00, la primera ya no autoriza. Python compara datetimes conscientes de zona considerando el instante; uno sin zona no puede tratarse silenciosamente como UTC. La hora fija de aula permite reproducir casos sin depender del reloj real.

| Contexto | Resultado |
|---|---|
| 12:00 UTC al inicio | dentro |
| 12:59:59 UTC | dentro |
| 13:00 UTC al fin | fuera |
| revisión nueva no aprobada | fuera |
| operación no incluida | fuera |

Un reloj monotónico sirve para medir duraciones de un proceso, no para decidir ventanas calendarias. Una fuente con zona horaria verifica instantes, no garantiza que un sistema remoto esté sincronizado. En producción hacen falta un reloj confiable, revocación y prueba de procedencia de la aprobación.

## Detener en vez de improvisar

Si la identidad del artefacto cambia entre autorización y ejecución, el resultado correcto es detener; no reinterpretar el cambio como permiso implícito. Si falla el mecanismo de evidencia, se reevalúa el alcance y se clasifica como bloqueado. Un test que no termina no es un pase. Los métodos del módulo no toman destinos externos ni ejecutan cambios de red, ficheros sensibles o sistemas reales.

La condición de parada debe precisar qué hacer si se observa una modificación no prevista: registrar el mínimo de evidencia autorizado, suspender la actividad, informar al responsable, preservar el estado en vez de continuar acumulando observaciones y aplicar el plan de recuperación autorizado. En un laboratorio de memoria, cerrar las conexiones elimina el estado de ejercicio; no es una garantía de borrado forense de memoria.

**Experimento:** altera únicamente el objeto Alcance de aula, no la autorización de una organización. Predice el caso de operación válida con revisión incompatible. Contrasta con `alcance.py`; explica por qué una evidencia producida fuera de ventana no debería mezclarse con un ensayo aprobado.

Referencias: R192, R255 y reglas de laboratorio del repositorio.
