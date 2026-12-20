# Laboratorio M — Componentes, versiones y digest

[Volver al módulo](../README.md) · [Código original](../codigo/software.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

El ejemplo distingue componentes directos e indirectos, versión faltante y referencia de imagen mutable por tag. Un digest señala contenido, no confianza ni procedencia. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/software.py
```

Resultado registrado:

```text
({'componentes': 2, 'version_conocida': 1, 'sin_version': ['C2'], 'directos': 1, 'aristas': 1}, 'sin_digest_explicito')
```

## Experimento controlado

Evalúa la misma referencia con tag y digest sintético. No resuelvas una imagen, no instales dependencias.

```bash
PYTHONPATH=codigo python3 -B -c "import software as m; assert m.referencia_imagen('lab/app:1.0')=='sin_digest_explicito'; assert m.referencia_imagen('lab/app@sha256:'+'a'*64)=='digest_explicito'"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k SoftwareTest -v
```

Registro de referencia:
```text
----------------------------------------------------------------------
Ran 7 tests in 0.000s

OK
```

## Entrega y análisis

1. Registra versión de Python, revisión del archivo, resultado observado y resultado esperado.
2. Explica qué propiedad varió en el experimento y qué atributos quedaron invariantes.
3. Identifica una inferencia que sería inválida en infraestructura real; indica qué evidencia autorizada faltaría.
4. Adjunta la evidencia mínima y distingue resultados negativos, ausencia de dato y ejecución fallida.
5. No modificar el entorno: conserva el fixture original; los sockets propios se cierran al terminar. Si deseas experimentar, hazlo en una copia local sin datos reales.
