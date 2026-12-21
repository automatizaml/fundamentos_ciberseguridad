# 20.49 — Profundización: refresh concurrente y familia revocada

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L34-concurrencia_refresh.md) · [Código](codigo/concurrencia_refresh.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### La carrera que un ejemplo secuencial no prueba

En una SPA con varias pestañas, dos renovaciones simultáneas son posibles sin intención maliciosa. Supongamos R1 y R2 reciben el mismo refresh raw. Si cada worker lee usado=0 antes de escribir y actualiza sin condición ni lock coherente, ambos pueden emitir sucesores válidos. Detectar replay después ya no conserva una única cadena. Necesitamos una transición indivisible, que dependa de la misma versión de estado consultada. Con SQLite, BEGIN IMMEDIATE serializa escritores; con PostgreSQL se pueden diseñar lock de fila, UPDATE condicional con RETURNING, constraint y transacción, con semántica e aislamiento específicos. El lenguaje SQL no garantiza por sí solo la atomicidad de secuencia lectura/decisión/escritura.

### Experimento reproducible

Concurrencia_refresh.py crea un archivo SQLite dentro de TemporaryDirectory privado propio, inicia una familia, cierra conexión inicial y crea dos hilos. Cada uno abre su propia conexión, inicializa esquema idempotente y espera una barrera. Ambos intentan rotar el mismo raw, que jamás se imprime. El orden de adquisición del lock no se garantiza; prueba se expresa como multiconjunto ordenado de resultados. Un resultado ROTADO, uno REUSO; la familia queda revocada y el sucesor no puede renovar. Dos filas de tokens: anterior consumido y sucesor existente; familia revocada impide uso. La política es estricta: no ofrece ventana de gracia. La barrera sincroniza el inicio, no prueba simultaneidad exacta de instrucciones de CPU; el mecanismo depende de lock del motor.

Caso de respuesta perdida: cliente A rota bien, respuesta no llega, reintenta anterior, el servidor detecta reuso. Bajo política estricta revoca familia y solicita nueva auth; no es necesariamente evidencia de compromiso. El cliente debe coordinar llamadas de renovación (single flight), manejar error de autenticación y no reintentar ilimitadamente. Una política de tolerancia requiere análisis cuidadoso del vínculo, reintentos, identidad y autoridad; no se implementa.

El test anterior de rollback crea trigger que aborta inserción de sucesor. Después del fallo usado vuelve a 0. El test concurrente demuestra resultado distinto: dos transacciones terminan y reuso revoca. Ambas observaciones dependen del motor de aula. No prueban DB distribuida, procesos en diferentes hosts, Redis o caída de nodo. El archivo temporal se elimina al terminar, no se guarda raw fuera de memoria. En producción, pruebas adicionales de timeouts de lock, deadlock/aborto, retries acotados, transacciones en pool, failover y ventanas de access token.

**Ejercicio:** describe tres escenarios: primer canje correcto, inserción abortada y dos canjes. En cuál se revoca familia y qué estado conserva cada uno. Compara estados del programa, no códigos HTTP inventados.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L34-concurrencia_refresh.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R399, R412, R422 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
