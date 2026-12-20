# 3.2 — Procesos, hilos, planificación y señales

[Índice](README.md) · [Anterior](01-kernel-y-llamadas.md) · [Siguiente](03-identidades-linux.md)

**Objetivo:** interpretar estados, relaciones PID/PPID y códigos de salida; construir una prueba de límite de ejecución.

## De un programa a una ejecución

El programa es una descripción almacenada. Un proceso es una instancia de ejecución con espacio de direcciones, recursos abiertos y contexto de seguridad. Los hilos de un proceso comparten buena parte de ese espacio y de sus recursos, pero mantienen su propio contexto de ejecución, pila y registros. El planificador distribuye el tiempo de CPU entre entidades ejecutables; concurrencia no exige paralelismo físico.

| Identificador o dato | Qué informa | Qué no demuestra |
|---|---|---|
| PID | Identificador dentro de un ámbito y momento | Identidad permanente |
| PPID | La relación padre reportada | Autoría definitiva de cada acción |
| UID/SID/token | Credenciales asociadas | Usuario web específico |
| Tiempo CPU | Tiempo consumido ejecutando | Latencia total vista por el usuario |
| Memoria residente | Medida de memoria física asociada | Memoria exclusivamente propia |

Los PID pueden reutilizarse. En Linux además hay namespaces: el mismo proceso puede tener diferentes PID visibles según el espacio de nombres. No se debe identificar un proceso en un informe únicamente por PID si el tiempo importa. Combina fecha de arranque, observación y contexto.

## Estados y ciclo de vida

Un proceso o hilo Linux puede estar ejecutándose/ejecutable, esperando, detenido o terminado pendiente de recolección (zombi). Las letras de ps se interpretan con su documentación: R, S, D, T, Z, entre otras. Son fotografías y aproximaciones; un proceso que duerme no está averiado necesariamente. Un hilo a la espera de E/S puede liberar CPU para otros.

En POSIX el proceso padre puede obtener el estado de terminación de su hijo mediante wait; las señales permiten notificar eventos. La terminación normal facilita liberar recursos. SIGTERM solicita terminar; SIGKILL no permite capturar la señal para una salida ordenada y conlleva más riesgo operativo. Este curso no pide terminar procesos ajenos: se controla únicamente el hijo creado por el laboratorio. Windows ofrece mecanismos de finalización y espera con semántica distinta, no un conjunto idéntico de señales.

## Límite de tiempo y códigos de salida

Un código cero suele comunicar éxito de programa conforme a su contrato; otro valor suele denotar algún estado no exitoso. No es una sentencia sobre integridad de datos ni existen significados universales para todos los códigos. Un timeout indica que una operación superó un presupuesto de espera; no permite saber automáticamente si fue CPU saturada, bloqueo, dependencia lenta o error de diseño.

En Python, subprocess.run permite formar una lista de argumentos, obtener salida y retorno y aplicar timeout. No hace falta invocar una shell para un programa fijo; así se evita interpretar metacaracteres del shell. Capturar salida sin límites de volumen puede agotar memoria en otros escenarios. En [03-A](laboratorios/03A-procesos.md), los programas son constantes, breves y propios; no se implementa un ejecutor general de comandos.

## Recursos compartidos y condiciones de carrera

Dos hilos ejecutan "leer saldo, sumar, escribir saldo"; ambos podrían observar el mismo valor anterior y perder una actualización. Que el planificador distribuya CPU correctamente no es suficiente: la aplicación debe usar sincronización o transacciones apropiadas. La protección de memoria entre procesos no garantiza coordinación de escritores sobre una base de datos.

En servidores, limitar trabajos simultáneos y presupuestos de tiempo controla recursos. Una tarea que termina repetidamente con error puede generar un bucle de reinicios; la política de supervisión debe tener límites y alertas. Relaciona este razonamiento con los módulos de Docker y hardening posteriores.

## Ejercicio

Dado un proceso de backup con pocos segundos de CPU pero 20 minutos transcurridos y un proceso de cálculo con 90% de CPU, enumera hipótesis y mediciones que las diferencian. No concluyas que el primero está comprometido. Ejecuta 03-A y registra los códigos definidos 0 y 7 y qué sucede cuando el hijo propio excede el plazo.

**Fuentes:** R08, R15, R17, R22.
