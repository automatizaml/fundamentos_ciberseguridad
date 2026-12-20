# Laboratorio P — Cobertura, antigüedad y excepciones

[Volver al módulo](../README.md) · [Código original](../codigo/metricas.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

El denominador es un universo esperado, no lo que consiguió devolver el inventario. La cobertura fresca es 1/3 aunque existan otras fichas. La excepción vigente no elimina la necesidad de control. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/metricas.py
```

Resultado registrado:

```text
{'universo': 3, 'vigente': 1, 'vencida': 1, 'desconocida': 1, 'sin_dueño': 1, 'cobertura_fresca': 0.3333333333333333}
```

## Experimento controlado

Evalúa un universo vacío y una excepción que vence exactamente al corte. No presentes un resultado nulo como 100%.

```bash
PYTHONPATH=codigo python3 -B -c "import metricas as m; from datetime import timedelta; assert m.resumen([],[],m.T0,timedelta(days=7))['cobertura_fresca'] is None; assert m.estado_excepcion(m.Excepcion('E1','equipo',m.T0,'E2'),m.T0)=='vencida'"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k MetricasTest -v
```

Registro de referencia:
```text
----------------------------------------------------------------------
Ran 10 tests in 0.000s

OK
```

## Entrega y análisis

1. Registra versión de Python, revisión del archivo, resultado observado y resultado esperado.
2. Explica qué propiedad varió en el experimento y qué atributos quedaron invariantes.
3. Identifica una inferencia que sería inválida en infraestructura real; indica qué evidencia autorizada faltaría.
4. Adjunta la evidencia mínima y distingue resultados negativos, ausencia de dato y ejecución fallida.
5. No modificar el entorno: conserva el fixture original; los sockets propios se cierran al terminar. Si deseas experimentar, hazlo en una copia local sin datos reales.
