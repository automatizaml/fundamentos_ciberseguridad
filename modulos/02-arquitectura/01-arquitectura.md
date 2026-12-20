# Lección 2.1 — Un computador como sistema

[Inicio del módulo](README.md) · [Siguiente](02-representacion-binaria.md)

## 1. Qué sucede entre una orden y su resultado

En el módulo anterior modelamos un portal como un conjunto de servicios. Ahora reducimos el nivel de abstracción: el servidor es hardware que ejecuta instrucciones y mueve datos. Una instrucción de alto nivel como mostrar un documento termina involucrando operaciones sobre memoria, cálculos, transferencias de entrada y salida y servicios del sistema operativo.

No todas las máquinas tienen la misma distribución física; un teléfono, un servidor x86-64 y un portátil ARM pueden combinar componentes de maneras distintas. El modelo lógico introduce subsistemas y sus responsabilidades, no impone un diseño de placa madre.

```mermaid
flowchart TB
    CPU["CPU: control, ejecución y registros"]
    C["Cachés"]
    RAM["Memoria principal"]
    IO["Controladores de entrada y salida"]
    SSD["Almacenamiento persistente"]
    N["Interfaz de red"]
    CPU <--> C <--> RAM
    CPU <--> IO
    IO <--> SSD
    IO <--> N
```

Los enlaces simplifican una interconexión real, que puede contener controladores de memoria integrados, buses, enlaces punto a punto y múltiples niveles de caché.

## 2. Subsistemas principales

| Componente | Función | Ejemplo de problema de seguridad |
|---|---|---|
| CPU | Interpreta instrucciones de máquina y opera sobre datos | Ejecutar operaciones con un nivel de privilegio indebido |
| Registros | Estado rápidamente accesible de la ejecución | Estado de contexto incorrecto al cambiar entre tareas |
| RAM | Conserva instrucciones y datos activos | Lectura de memoria fuera de la autorización prevista |
| Caché | Reduce latencia al mantener temporalmente datos o instrucciones | Interacciones que hacen observable información indirecta |
| Almacenamiento | Conserva datos más allá de una ejecución | Pérdida o corrupción de datos |
| Controlador E/S | Intermedia comunicación con dispositivo | Firmware o driver incorrecto, acceso indebido a recursos |
| Firmware | Código de inicialización/control de componentes | Estado inicial no confiable |

Un procesador puede incorporar varios núcleos y dispositivos especializados. Distinguimos núcleo físico, hilo hardware y proceso de aplicación: no son equivalentes. Un proceso puede usar distintos núcleos a lo largo del tiempo y un núcleo puede ejecutar distintos procesos. Estudiaremos la planificación del sistema operativo en el módulo 03.

## 3. Modelo de programa almacenado

La arquitectura conceptual de programa almacenado expresa que las instrucciones están representadas como información accesible por la máquina. El procesador recupera instrucciones, identifica su operación y ejecuta los efectos definidos. Los computadores actuales optimizan este proceso con predicción, múltiples unidades, cachés, ejecución superpuesta y otras técnicas; no debe suponerse que una instrucción termina por completo antes de acceder a la siguiente.

En un programa habitual, las instrucciones se cargan a espacios de memoria asociados al proceso. El sistema operativo establece las condiciones y permisos. El hardware comprueba accesos. El ejecutable en disco no es idéntico al proceso en ejecución: se crean regiones de código, datos, contexto y recursos, y algunos componentes se cargan dinámicamente.

## 4. De código fuente a operaciones

```mermaid
flowchart LR
    A["Código fuente"] --> B["Compilador/Intérprete"]
    B --> C["Instrucciones de máquina ejecutadas"]
    C --> D["Registros y memoria"]
    D --> E["Efecto observable"]
```

Un ejecutable C nativo se compila para una ISA y entorno concretos. En la implementación habitual de Python (CPython), el código se transforma en bytecode del intérprete; las rutinas nativas del intérprete corren como instrucciones del procesador. El bytecode Python no es el lenguaje de máquina de la CPU. Distintas implementaciones pueden utilizar otros mecanismos.

La seguridad de una aplicación depende de todas las capas. Un lenguaje que comprueba límites ayuda a reducir ciertos errores de memoria, pero no elimina las fallas de autorización ni valida automáticamente todos los formatos externos. Componentes nativos y bibliotecas siguen sujetos a sus propias garantías.

## 5. El caso Servicios Andinos

Considera un archivo de documento de la empresa ficticia. Al leerlo, la aplicación puede solicitar al sistema operativo que abra el archivo y transfiera bytes desde el almacenamiento o la caché. La CPU ejecuta código que interpreta esos bytes, prepara una respuesta y la entrega a un mecanismo de comunicación. Si el archivo está en la caché, quizá no se necesite leer nuevamente el dispositivo durante esa operación.

El análisis de riesgos puede hacerse en cada nivel: acceso indebido al archivo, datos de entrada mal interpretados, recursos agotados, código del arranque alterado. Un mecanismo de seguridad en la capa de aplicación no reemplaza los permisos del sistema operativo. Tampoco una CPU moderna decide por sí sola a quién pertenece un documento.

## 6. Preguntas

1. ¿Qué diferencia hay entre núcleo, proceso y programa almacenado?
2. ¿Por qué un archivo disponible en la RAM no garantiza que permanezca tras apagar?
3. Si un intérprete detecta una excepción al validar un dato, ¿significa que el equipo físico sufrió un error de hardware?

**Fuentes:** [R08 y R09](../../docs/referencias.md).
