# 4.3 — Expresiones regulares y análisis de registros

[Índice](README.md) · [Anterior](02-flujo-funciones-errores.md) · [Siguiente](04-csv-json.md)

**Objetivo:** construir una gramática pequeña para eventos de SAD, diferenciar coincidencia parcial de validación completa y comprobar semántica.

## Del texto a campos

Una expresión regular (regex) describe patrones de cadenas. No es lenguaje universal para interpretar cualquier formato. CSV con comillas, JSON con anidación y protocolos binarios requieren parsers de sus formatos. Para un log artificial simple de cuatro campos sí puede servir.

Ejemplo de evento ficticio:

```text
2026-01-01T10:02:00Z servicio=backup-demo estado=OK ms=30
```

Contrato del módulo: fecha UTC exactamente con esa forma, un espacio, nombre de servicio de lista cerrada, estado OK/ERROR y latencia en milisegundos con 1–5 dígitos entre 0 y 60000. No colapsamos espacio ni admitimos campos de más.

| Elemento | Función |
|---|---|
| [0-9] | Dígito ASCII |
| {4} | Exactamente cuatro repeticiones |
| {1,5} | Entre una y cinco |
| (a\|b) | Alternativa |
| (?P<utc>...) | Grupo con nombre |
| fullmatch | Exige que todo el texto corresponda al patrón |
| search | Busca coincidencia en algún lugar |
| finditer | Itera coincidencias reportando posiciones |

En Python, usa cadena cruda r"..." para evitar que la sintaxis de cadenas interprete barras invertidas antes que el motor. Distingue `\d` (según modo Unicode puede incluir dígitos no ASCII) de [0-9] cuando un protocolo especifica ASCII. re.ASCII afecta varias clases y límites de palabra.

```python
import re
p = re.compile(r"AS-[0-9]{3}", re.ASCII)
print(bool(p.fullmatch("AS-010")))         # True
print(bool(p.fullmatch("AS-010-extra")))   # False
print(bool(p.search("AS-010-extra")))      # True
```

No reemplaces fullmatch por search en una validación. Además, las anclas ^ y $ dependen de flags y $ tiene semántica particular ante LF final; fullmatch expresa de forma directa el requisito de cadena completa.

## Sintaxis no es semántica

La cadena 2026-02-30T10:06:00Z tiene forma de fecha, pero febrero 30 no es válido. El patrón del [lector](codigo/lector_logs.py) extrae texto; datetime.strptime comprueba calendario. El campo ms puede coincidir con cinco dígitos y todavía ser 60001. Se valida rango tras convertir. Asimismo, el evento de nombre permitido no acredita que un servicio lo haya emitido; para autenticidad hace falta origen protegido.

```mermaid
flowchart TD
    A[Entrada acotada] --> B[Coincidencia completa]
    B --> C{Campos válidos}
    C -->|Sí| D[Conteos por servicio]
    C -->|No| E[Número de registro rechazado]
    D --> F[Resumen]
    E --> F
```

El parser limita tamaño del archivo, número de líneas y longitud antes de aplicar regex. Su patrón tiene cuantificadores acotados y alternativas fijas. Ciertos patrones con ambigüedad y repeticiones anidadas pueden provocar retroceso excesivo ante entradas adversas. No es suficiente limitar el tamaño si un patrón sigue siendo costoso; prefiere gramáticas simples, pruebas de rendimiento y límites. No permitas patrones arbitrarios enviados por usuarios en este ejemplo.

## Contar sin ocultar calidad

El archivo mixto de SAD tiene ocho líneas: seis válidas y dos rechazadas. Los errores de aplicación (estado ERROR dentro de registros válidos) son distintos de errores de formato. Por servicio backup-demo tiene tres observaciones válidas y dos errores. Portal-demo tiene tres y un error. El resumen conserva los números 7 y 8 de rechazo.

Error por evento válido de backup = 2/3. Tasa de rechazo de entrada = 2/8. Ninguna mide indisponibilidad temporal; faltan denominadores adecuados y cobertura de instrumentación. Un resumen bien formado no necesariamente describe la realidad si sus datos se han manipulado o perdido.

**Práctica:** [04-B](laboratorios/04B-logs.md). Añade una prueba de sufijo, fecha inválida y longitud excesiva. Consulta el [catálogo de regex](anexos/B-regex.md) y explica por qué un patrón que coincide con JSON no sustituye json.loads.

**Fuentes:** R34, R33 y R29.
