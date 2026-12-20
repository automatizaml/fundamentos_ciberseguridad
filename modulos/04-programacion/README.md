# Módulo 04 — Fundamentos de programación aplicada a ciberseguridad

[Anterior: módulo 03](../03-sistemas-operativos/README.md) · [Siguiente: módulo 05](../05-redes/README.md) · [Programa](../../docs/programa.md)

**Nivel:** inicial a intermedio. **Dedicación estimada:** 24–32 horas (no pilotada). Requisitos: módulos 01–03, editor y terminal, Python 3.10+. Bash/GNU Linux y Git opcionales según laboratorio; PowerShell 5.1/7 en Windows, opcional. No se necesitan librerías externas ni permisos administrativos. Todos los registros son sintéticos de SAD, empresa ficticia. Se utiliza un par de sockets conectados localmente, sin abrir un servicio de red a terceros.

En seguridad, automatizar no consiste en ejecutar comandos más rápido. Consiste en expresar una política, delimitar datos y recursos, producir un resultado auditable, tratar los errores y demostrar mediante pruebas que el programa cumple su contrato.

## Resultados de aprendizaje

- Representar datos con tipos adecuados, distinguir datos de instrucciones y aplicar validaciones explícitas.
- Organizar código en funciones y módulos, controlar iteraciones, excepciones y límites.
- Extraer campos de registros mediante expresiones regulares acotadas y validar su semántica.
- Importar CSV, producir JSON, detectar duplicados y reportar entradas inválidas sin publicar datos sensibles.
- Comparar archivos de prueba mediante un manifiesto SHA-256 y distinguir evidencia de garantías.
- Explicar protocolos de mensajes a nivel de bytes, encuadre, longitud, lectura parcial, EOF y timeout.
- Diseñar CLI y orquestadores Bash/PowerShell que conserven estados de error.
- Escribir pruebas unitarias/negativas y versionar una revisión con Git.
- Documentar dependencia, versión, cobertura y limitaciones.

## Lecciones

| Lección | Tema |
|---|---|
| [4.1](01-python-y-datos.md) | Python, entorno, tipos, estructuras y contratos |
| [4.2](02-flujo-funciones-errores.md) | Control de flujo, funciones, módulos, excepciones y recursos |
| [4.3](03-expresiones-regulares.md) | Expresiones regulares, parsing de logs y validación semántica |
| [4.4](04-csv-json.md) | CSV, JSON, calidad de datos y reportes |
| [4.5](05-archivos-integridad.md) | Rutas, archivos, hashing incremental y manifiestos |
| [4.6](06-sockets.md) | Sockets conectados, protocolo de mensajes y framing |
| [4.7](07-cli-bash-powershell.md) | CLI, Bash, PowerShell y automatización defensiva |
| [4.8](08-pruebas.md) | Pruebas, regresión y calidad de código |
| [4.9](09-git-y-entornos.md) | Git, reproducibilidad, dependencias y cambios revisados |

## Laboratorios de programación

| Laboratorio | Código | Evidencia |
|---|---|---|
| [04-A: inventario validado](laboratorios/04A-inventario.md) | [Python](codigo/inventario.py) | Validación, salida ordenada, duplicados |
| [04-B: parser de eventos](laboratorios/04B-logs.md) | [Python](codigo/lector_logs.py) | Analizar seis registros válidos y dos rechazados |
| [04-C: CSV a JSON](laboratorios/04C-csv-json.md) | [Python](codigo/csv_json.py) | Importación tipada, 4 aceptados y 2 rechazados |
| [04-D: manifiesto de integridad](laboratorios/04D-integridad.md) | [Python](codigo/integridad.py) | Archivo igual, distinto, ausente y no verificable |
| [04-E: protocolo de mensajes local](laboratorios/04E-sockets.md) | [Python](codigo/mensajes.py) | Encuadre, UTF-8, dos mensajes, EOF y límite |
| [04-F: CLI y orquestación](laboratorios/04F-automatizacion.md) | [Python](codigo/analizador.py) · [Bash](codigo/ejecutar_revision.sh) · [PowerShell](codigo/ejecutar_revision.ps1) | Códigos 0/1/2/3, salida JSON y mensajes de error |
| [04-G: pruebas y regresión](laboratorios/04G-pruebas.md) | [Suite de pruebas](tests/test_laboratorios.py) | 34 casos, modificación de copia y regresión |
| [04-H: Git y revisión](laboratorios/04H-git.md) | Repositorio local temporal con script mínimo | Diferencias, staging, historial, prueba y limpieza |

## Anexos

- [A — Catálogo Python: sintaxis y biblioteca estándar](anexos/A-python.md).
- [B — Catálogo de expresiones regulares y validaciones](anexos/B-regex.md).
- [C — Automatización Bash y PowerShell](anexos/C-shell.md); complementa los [catálogos del módulo 03](../03-sistemas-operativos/README.md).
- [D — Catálogo Git, entornos y pruebas](anexos/D-git-pruebas.md).
- [E — Patrones de calidad y recetas defensivas](anexos/E-recetas.md).

## Evaluación

[Evaluación y proyecto de cierre](evaluacion.md) · [Soluciones y rúbrica](soluciones.md) · [Glosario](glosario.md) · [Referencias](../../docs/referencias.md) · [Registro de pruebas](registro-pruebas.md).

Los seis programas Python y Bash se probaron en Linux. PowerShell y Windows no se ejecutaron en esta entrega. Los ejemplos adicionales de anexos son referencias: no se ejecutaron exhaustivamente. El objetivo de aprendizaje es reproducir e interpretar, no copiar comandos indiscriminadamente.

Estado editorial: aprobado por Luciano Badilla el 19-12-2026.
