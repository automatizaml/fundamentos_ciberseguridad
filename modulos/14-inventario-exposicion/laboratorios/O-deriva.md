# Laboratorio O — Cambios entre dos snapshots

[Volver al módulo](../README.md) · [Código original](../codigo/deriva.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

La clave es asset/namespace/servicio. La ausencia de un elemento solo indica retiro observado si la cobertura actual de ese activo es completa. El diff no ejecuta correcciones. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/deriva.py
```

Resultado registrado:

```text
{'nuevos': (('VM1', 'HOST', 'proxy'),), 'previo_desconocido': (), 'retirados_observados': (), 'actual_desconocido': (('VM2', 'HOST', 'bd'),), 'cambiados': (('VM1', 'HOST', 'api'),), 'iguales': ()}
```

## Experimento controlado

Compara el fixture y comprueba que BD ausente no se marca retirada. Después modifica cobertura sintética para observar cómo cambia el resultado.

```bash
PYTHONPATH=codigo python3 -B -c "import deriva as m; from dataclasses import replace; a,b=m.ejemplo(); assert m.comparar(a,b)['actual_desconocido']; assert m.comparar(a,replace(b,cobertura=b.cobertura|{'VM2'}))['retirados_observados']"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k DerivaTest -v
```

Registro de referencia:
```text
----------------------------------------------------------------------
Ran 8 tests in 0.000s

OK
```

## Entrega y análisis

1. Registra versión de Python, revisión del archivo, resultado observado y resultado esperado.
2. Explica qué propiedad varió en el experimento y qué atributos quedaron invariantes.
3. Identifica una inferencia que sería inválida en infraestructura real; indica qué evidencia autorizada faltaría.
4. Adjunta la evidencia mínima y distingue resultados negativos, ausencia de dato y ejecución fallida.
5. No modificar el entorno: conserva el fixture original; los sockets propios se cierran al terminar. Si deseas experimentar, hazlo en una copia local sin datos reales.
