# Lección 2.3 — CPU, instrucciones, registros y flujo de ejecución

[Anterior](02-representacion-binaria.md) · [Inicio](README.md) · [Siguiente](04-memoria-y-aislamiento.md)

## 1. ISA y microarquitectura

La ISA (Instruction Set Architecture) define la interfaz visible para software de bajo nivel: conjuntos de instrucciones, registros arquitectónicos, modos, comportamiento de operaciones y mecanismos como excepciones y traducción, según la arquitectura. La microarquitectura describe cómo se implementan esas operaciones internamente. Dos procesadores que soportan la misma ISA pueden ejecutar el mismo programa compatible mediante diseños internos distintos.

x86-64 y AArch64 son ejemplos de arquitecturas de instrucciones. Un binario compilado para una no se ejecuta nativamente en la otra sin un mecanismo adicional de traducción o emulación. La compatibilidad depende además del sistema operativo, bibliotecas y ABI (convención de interfaz binaria), no solo de la ISA. En el módulo 03 estudiaremos más sobre procesos y carga de programas.

## 2. Elementos de una ejecución

- Registro de propósito general: mantiene operandos, resultados y en ocasiones direcciones.
- Contador de programa (PC): representa la ubicación lógica de la instrucción en el flujo según la ISA.
- Registro de estado: puede contener indicadores de resultados y condiciones.
- Puntero de pila: participa en organización de datos de llamadas, interrupciones o contextos según la convención.
- Unidades funcionales: realizan operaciones aritméticas, lógicas, cargas y almacenamientos.

En sistemas reales hay particularidades y registros adicionales. No todos los registros son accesibles para software de usuario; algunos cambios son exclusivos de contextos privilegiados.

## 3. Ciclo simplificado de instrucciones

```mermaid
flowchart LR
    PC["Contador de programa"] --> A["Obtener instrucción"]
    A --> B["Decodificar"]
    B --> C["Obtener operandos"]
    C --> D["Ejecutar"]
    D --> E["Actualizar estado"]
    E --> PC
```

El dibujo representa el efecto visible de una secuencia sencilla. Procesadores modernos pueden superponer operaciones, ejecutar ciertas instrucciones fuera de orden y predecir el flujo. Deben respetar las garantías arquitectónicas y de ordenamiento aplicables. Es importante distinguir el orden lógico que observa el programa de la actividad interna de ejecución.

En una CPU didáctica de 8 bits con registros A y B, podríamos escribir:

```text
MOV A, 5
MOV B, 7
ADD A, B
STORE 0, A
HALT
```

Al completar el ejemplo, A=12, B=7 y la posición 0 contiene 12. El PC avanza después de cada instrucción excepto si una instrucción altera el flujo; HALT detiene la simulación. Este lenguaje es inventado para el curso y no constituye ensamblador ARM ni x86.

## 4. Flujo de control, excepciones e interrupciones

Una instrucción de salto modifica el flujo, por ejemplo al implementar un bucle o una decisión condicional. Una excepción generalmente está asociada a una situación durante la ejecución, como una operación inválida o una falta de página. Una interrupción puede indicar un evento externo al flujo normal, como una notificación del hardware. Los detalles, clasificación y semántica dependen de la arquitectura.

El procesador y el sistema operativo cooperan para conservar el contexto necesario y transferir el control a un manejador. Una interrupción no significa automáticamente un incidente de seguridad. Una falta de página (page fault) tampoco implica intrusión: puede corresponder a una página que aún no está presente, que el sistema sabe cargar cuando es necesaria, o a un acceso inválido que debe rechazarse.

Cuando el sistema operativo alterna tareas, conserva los elementos de contexto necesarios para reanudar cada tarea y cambia las condiciones de traducción/protección según corresponda. No basta con congelar un código para aislarlo: los recursos y permisos deben estar delimitados.

## 5. Consecuencias de seguridad

La CPU no interpreta la intención comercial. Una suma se ejecuta de acuerdo con su tipo de instrucción, no con la regla de negocio que debería garantizar un total correcto. Las capas de software deben validar entradas, manejar errores y comprobar invariantes esperadas.

Las explicaciones de seguridad de la microarquitectura también deben distinguir garantías arquitectónicas de efectos físicos observables. Por ejemplo, que un acceso esté prohibido arquitectónicamente no constituye por sí solo una demostración de que no existe ningún efecto lateral observable. Las mitigaciones deben consultarse para la plataforma y versión concreta; no estudiaremos técnicas ofensivas de canal lateral en esta unidad.

## 6. Práctica

El simulador del [laboratorio 02-B](laboratorios/02B-cpu.md) ejecuta operaciones sobre registros de 8 bits, valida direcciones simuladas y aplica un límite de pasos. Podrás alterar constantes y comprobar los efectos esperados sin ejecutar instrucciones nativas ni acceder a memoria de otros procesos.

**Fuentes:** [R08, R09 y R10](../../docs/referencias.md).
