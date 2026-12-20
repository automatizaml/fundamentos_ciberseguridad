# Laboratorio E — Estado de unidades y activación por socket

[Volver al módulo](../README.md) · [Código original](../codigo/servicios.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

Activo, habilitado, socket activo y escucha observada son dimensiones distintas. Un servicio inactivo puede activarse mediante una unidad socket; el modelo no consulta systemd. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/servicios.py
```

Resultado registrado:

```text
['activacion_posible_revisar', 'escucha_observada', 'sin_escucha_observada_en_snapshot']
```

## Experimento controlado

Compara habilitada sin servicio activo con la presencia del socket y una observación faltante.

```bash
PYTHONPATH=codigo python3 -B -c "import servicios as m; assert m.interpretar(m.Servicio('A',True,True,False,True,False))=='activacion_posible_revisar'; assert m.interpretar(m.Servicio('A',True,True,None,None,None))=='indeterminado'"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k ServiciosTest -v
```

Registro de referencia:
```text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```

## Entrega y análisis

1. Registra versión de Python, revisión del archivo, resultado observado y resultado esperado.
2. Explica qué propiedad varió en el experimento y qué atributos quedaron invariantes.
3. Identifica una inferencia que sería inválida en infraestructura real; indica qué evidencia autorizada faltaría.
4. Adjunta la evidencia mínima y distingue resultados negativos, ausencia de dato y ejecución fallida.
5. No modificar el entorno: conserva el fixture original; los sockets propios se cierran al terminar. Si deseas experimentar, hazlo en una copia local sin datos reales.
