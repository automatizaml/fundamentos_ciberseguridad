# Laboratorio C — Familias, bind y namespace

[Volver al módulo](../README.md) · [Código original](../codigo/direcciones.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

La clase de IP no define exposición. El modelo cruza familia, namespace, protocolo y bind; no prueba tráfico ni rutas. El comodín IPv6 con V6ONLY desconocido mantiene la duda para IPv4. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/direcciones.py
```

Resultado registrado:

```text
['documentacion', 'loopback', 'indeterminado']
```

## Experimento controlado

Compara un bind IPv6 con V6ONLY True, False y None. Repite en otro namespace; no cambies el sistema operativo.

```bash
PYTHONPATH=codigo python3 -B -c "import direcciones as m; assert [m.admite(m.Bind('N1','::',8080,'tcp',v),'N1','192.0.2.10',8080,'tcp').value for v in (True,False,None)]==['no','si','indeterminado']"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k DireccionesTest -v
```

Registro de referencia:
```text
----------------------------------------------------------------------
Ran 19 tests in 0.001s

OK
```

## Entrega y análisis

1. Registra versión de Python, revisión del archivo, resultado observado y resultado esperado.
2. Explica qué propiedad varió en el experimento y qué atributos quedaron invariantes.
3. Identifica una inferencia que sería inválida en infraestructura real; indica qué evidencia autorizada faltaría.
4. Adjunta la evidencia mínima y distingue resultados negativos, ausencia de dato y ejecución fallida.
5. No modificar el entorno: conserva el fixture original; los sockets propios se cierran al terminar. Si deseas experimentar, hazlo en una copia local sin datos reales.
