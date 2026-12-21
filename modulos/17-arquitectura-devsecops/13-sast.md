# 17.13 — SAST: análisis estático, oráculos y límites de inferencia

[Índice](README.md) · [Laboratorio M](laboratorios/M-sast.md)

**Objetivo:** distinguir hallazgos sintácticos, flujos de datos y verificación del software.

SAST analiza representaciones del código sin ejecutar la aplicación. Puede usar expresiones, árboles sintácticos, resolución de símbolos, flujo de control y flujo de datos. Una regla simple encuentra patrones de código, no necesariamente una vulnerabilidad aplicable. Un analizador que sigue datos entre funciones puede aproximar cómo una entrada llega a una operación sensible, pero depende de modelos del lenguaje y bibliotecas. Una alerta requiere contexto, evidencia y decisión; ausencia de alerta no equivale a ausencia de defecto.

Nuestro programa usa la API ast de Python para parsear una fuente fija de máximo 4096 bytes. Camina el árbol buscando llamadas directas por nombre a un grupo de funciones prohibidas por política de un artefacto offline y algunos imports de módulos ajenos a esa política. Detecta sintaxis inválida, registra línea y regla y ordena resultados. No ejecuta ninguna fuente analizada. El caso de control negativo es el texto inocuo breakpoint(), que solo se parsea. El artefacto final usa una fuente mínima estado() sin dependencias externas. El análisis se ejecuta sobre los bytes de app.py que serán empaquetados, no sobre un archivo distinto seleccionado con comodidad.

```text
cadena fuente -> ast.parse -> árbol -> reglas -> hallazgos
                                       |
                                       +--> contrato y revisión humana
```

| Texto de aula | Resultado |
|---|---|
| definición estado() que devuelve un objeto literal | sin hallazgos de regla |
| breakpoint() | LLAMADA línea 1 |
| import socket | IMPORT línea 1 |
| asignar texto literal 'breakpoint()' | sin hallazgo de llamada |
| def incompleta | SINTAXIS |

Esta regla no resuelve nombres ni alias, no entiende llamadas indirectas, dependencias, reflexión, imports dinámicos, configuración o semántica de control. Tampoco sabe si determinada llamada permitida es peligrosa por su contexto. No usarla como detector general o como política de ejecución de código no confiable; AST no es sandbox. Una firma de patrón es la unidad de política en este ejercicio, no un juicio universal sobre el lenguaje Python.

## Gate y mejora

Registrar regla, versión del scanner, archivo y revisión, resultado y alcance. Si se bloquea por un falso positivo, revisar el caso con responsable y justificación acotada, no eliminar todas las comprobaciones. Para un sistema real combinar revisión de código, análisis estático y pruebas negativas específicas de autorización, entrada y efectos. DAST examina comportamiento de una implementación en ejecución dentro de un entorno autorizado; no se ejecuta ni se diseña una prueba ofensiva aquí. El módulo 16 ofrece contratos de control como otro tipo de evidencia.

**Actividad:** compara la detección de una llamada con un literal de texto idéntico. Explica qué propiedad no se podrá probar con esta regla aunque el resultado sea vacío. Referencias R287, R255, R256.
