# Laboratorio B — Procedencia, vigencia y conflicto

[Volver al módulo](../README.md) · [Código original](../codigo/observaciones.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

Las dos observaciones vigentes discrepan sobre build. El algoritmo conserva referencias a ambas, sin elegir la fuente más cómoda. Una medición vencida no demuestra el estado actual. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/observaciones.py
```

Resultado registrado:

```text
(<Estado.CONFLICTO: 'conflicto'>, None, ('E1', 'E2'))
```

## Experimento controlado

Evalúa el mismo conjunto dos horas después y luego una fuente sola. Diferencia vencido de desconocido.

```bash
PYTHONPATH=codigo python3 -B -c "import observaciones as m; from datetime import timedelta; r=m.ejemplo(); assert m.reconciliar(r,'VM1','build',m.T0+timedelta(hours=2),timedelta(hours=1))[0]==m.Estado.VENCIDO; assert m.reconciliar(r[:1],'VM1','build',m.T0,timedelta(hours=1))[1]=='B1'"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k ObservacionesTest -v
```

Registro de referencia:
```text
----------------------------------------------------------------------
Ran 11 tests in 0.000s

OK
```

## Entrega y análisis

1. Registra versión de Python, revisión del archivo, resultado observado y resultado esperado.
2. Explica qué propiedad varió en el experimento y qué atributos quedaron invariantes.
3. Identifica una inferencia que sería inválida en infraestructura real; indica qué evidencia autorizada faltaría.
4. Adjunta la evidencia mínima y distingue resultados negativos, ausencia de dato y ejecución fallida.
5. No modificar el entorno: conserva el fixture original; los sockets propios se cierran al terminar. Si deseas experimentar, hazlo en una copia local sin datos reales.
