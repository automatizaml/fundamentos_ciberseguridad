# 4.4 — CSV, JSON y calidad de los datos

[Índice](README.md) · [Anterior](03-expresiones-regulares.md) · [Siguiente](05-archivos-integridad.md)

**Objetivo:** importar datos tabulares y serializar resultados estructurados de forma explícita, conservando errores y evitando inferencias ambiguas.

## Dos formatos, distintos contratos

CSV suele representar filas y columnas. No tiene tipos básicos explícitos en las celdas: una cadena "5" requiere conversión cuando se espera entero. Distintos dialectos usan separadores, comillas y terminaciones. En campos entrecomillados puede haber delimitadores y saltos de línea; dividir texto con split(",") no es un parser general.

```python
import csv, io
texto = 'nombre,nota\n"activo, pruebas",ok\n'
filas = list(csv.DictReader(io.StringIO(texto, newline="")))
print(filas)
```

La cabecera del laboratorio tiene cuatro nombres exactos; una fila duplicada por ID no se acepta. Se utiliza el mismo contrato de inventario de 04-A. csv.DictReader devuelve cadenas; las columnas sobrantes o ausentes aparecen con estructura distinta y se rechazan. El ordinal rechazado cuenta registros después de cabecera, no necesariamente número de línea física si existen campos multilínea.

JSON tiene objetos, arrays, cadenas, números, true/false/null. La biblioteca traduce valores a dict/list/str/int/float/bool/None. Una salida como {"aceptados":4} se entiende por programas distintos sin depender de alineación o colores de la terminal.

```python
import json
d = json.loads('{"verificado":false,"criticidad":5}')
assert d["verificado"] is False
print(json.dumps(d, ensure_ascii=False, sort_keys=True))
```

Que un JSON sea sintácticamente válido no significa que cumpla el esquema de negocio. Python json permite algunas extensiones y tratamiento de claves repetidas por defecto; un contrato que requiera JSON estricto necesita configurar/comprobar esos casos. No interpretes objetos de procedencia desconocida con pickle ni como código.

## Pipeline y calidad

- Leer un conjunto acotado de bytes, con codificación explícita y errors='strict'.
- Validar cabecera.
- Convertir columnas conforme a formato (la cadena "false" se transforma en False, no en bool("false")).
- Validar esquema, rango e identificadores.
- Rechazar duplicados y conservar ordinal sin copiar la fila completa.
- Agregar conteos y serializar.

Una fila rechazada no debe confundirse con un activo que no existe. En el ejemplo seis filas: se aceptan cuatro; dos se rechazan, una por duplicado y otra por criticidad fuera de rango. La salida por_tipo suma los activos aceptados. El modelo es de prueba y no resuelve corrección, actualización de duplicados ni deduplicación de eventos reales.

En exportaciones a hojas de cálculo, celdas controladas por terceros pueden ser interpretadas como fórmulas si la aplicación las abre. Un CSV bien formado no elimina ese riesgo. Nuestra muestra usa IDs y valores de lista cerrada; el reporte JSON solo contiene conteos y etiquetas validadas. Para exportaciones reales, diseñar política de neutralización y tipo de celda acorde al consumidor, no confiar en el mero uso de comillas. No incluimos cargas ofensivas.

## Del informe a la decisión

Conservar únicamente los conteos facilita minimizar datos, pero puede perder trazabilidad. En un proceso real, identificadores de filas rechazadas deben permitir revisión autorizada de la fuente, sin publicar datos personales. Versiona el contrato del esquema y fecha, y compara resultados de datos equivalentes. Si cambia la definición de criticidad, la comparación con informes anteriores requiere anotarlo.

**Práctica:** [04-C](laboratorios/04C-csv-json.md). Verifica qué pasa cuando se altera el orden de cabecera, se añade columna, o se escribe True con mayúscula en el CSV. Identifica por qué los casos de prueba son relevantes para nómina, respaldos y controles de servicios.

**Fuentes:** R35, R33 y R22.
