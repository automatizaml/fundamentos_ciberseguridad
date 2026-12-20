# Módulo 02 — Arquitectura y funcionamiento interno de computadores

[Anterior: módulo 01](../01-fundamentos/README.md) · [Programa](../../docs/programa.md) · [Siguiente: módulo 03](../03-sistemas-operativos/README.md)

**Estado editorial:** aprobado por Luciano Badilla el 19-12-2026.

**Nivel:** inicial a intermedio. **Dedicación estimada:** 12–16 horas (orientativa, no pilotada). Prerrequisitos: módulo 01 y familiaridad básica con archivos y terminal.

Antes de estudiar permisos, redes o aplicaciones, necesitamos entender qué representa la información físicamente, cómo una CPU ejecuta instrucciones, cómo un sistema aísla programas y cómo conserva datos.

## Resultados de aprendizaje

- Representar enteros y secuencias de bytes en distintas bases, tamaños y órdenes.
- Diferenciar la arquitectura de instrucciones (ISA) de la microarquitectura; explicar el ciclo de ejecución, registros, interrupciones y excepciones.
- Comprender jerarquía de memoria, direcciones virtuales, traducción y permisos de páginas.
- Distinguir memoria de almacenamiento, caché de disco y actualización atómica de durabilidad.
- Explicar qué papel tienen firmware, cadena de arranque y niveles de privilegio.
- Construir, ejecutar y verificar pequeños programas que ilustran estos mecanismos.

## Lecciones

| Lección | Tema |
|---|---|
| [2.1](01-arquitectura.md) | Componentes, interconexión y representación de instrucciones |
| [2.2](02-representacion-binaria.md) | Bits, bytes, bases, endianidad y validación de entradas |
| [2.3](03-cpu-ejecucion.md) | ISA, registros, ciclo de instrucción, interrupciones y excepciones |
| [2.4](04-memoria-y-aislamiento.md) | Memoria, caché, direcciones virtuales, traducción y permisos |
| [2.5](05-almacenamiento.md) | Persistencia, sistemas de archivos, consistencia y recuperación |
| [2.6](06-privilegios-y-arranque.md) | Privilegios de CPU, firmware, arranque seguro y límites |

## Laboratorios de programación

| Laboratorio | Código | Evidencia |
|---|---|---|
| [02-A: bytes y formato binario](laboratorios/02A-bytes.md) | [Python](codigo/representacion.py) + [C](codigo/bytes_c.c) | Conversiones, orden de bytes, rechazo de formatos inválidos |
| [02-B: CPU simulada](laboratorios/02B-cpu.md) | [Python](codigo/cpu_simulada.py) | Traza de registros, acceso a memoria y límite de ejecución |
| [02-C: memoria virtual](laboratorios/02C-memoria.md) | [Python](codigo/memoria_virtual.py) | Direcciones iguales en espacios distintos y verificaciones R/W/X |
| [02-D: almacenamiento y actualización](laboratorios/02D-persistencia.md) | [Python](codigo/persistencia.py) | Actualización validada de datos de prueba y conservación de estado ante error |
| [02-E: perfil del entorno propio](laboratorios/02E-perfil-local.md) | [Python](codigo/perfil_equipo.py) | Arquitectura observada, bits del puntero, PID propio y orden nativo |

Todos los ejercicios son autónomos y locales, sin dependencias externas ni permisos administrativos. Python 3.10+; compilador C11 opcional en 02-A. Los simuladores son modelos didácticos, no emuladores de instrucciones reales.

## Cierre

- [Evaluación](evaluacion.md)
- [Soluciones y rúbrica](soluciones.md)
- [Glosario](glosario.md)
- [Fuentes](../../docs/referencias.md)
- [Registro de pruebas y limitaciones](registro-pruebas.md)
