# Laboratorio A — Identidad estable y colisiones

[Volver al módulo](../README.md) · [Código original](../codigo/identidad.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

Construye dos claves iguales en recurso y región, pero distintas en cuenta. La dirección compartida se conserva como señal de reconciliación, no como razón para fusionar registros. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/identidad.py
```

Resultado registrado:

```text
(2, 1)
```

## Experimento controlado

Cambia la IP de un activo con replace; la clave permanece. Cambia el ambiente del segundo y comprueba que desaparece la colisión de aula.

```bash
PYTHONPATH=codigo python3 -B -c "import identidad as m; from dataclasses import replace; a=m.ejemplo(); assert a[0].clave==replace(a[0],ip='192.0.2.20').clave; assert not m.colisiones([a[0],replace(a[1],ambiente='pre')])"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k IdentidadTest -v
```

Registro de referencia:
```text
----------------------------------------------------------------------
Ran 9 tests in 0.000s

OK
```

## Entrega y análisis

1. Registra versión de Python, revisión del archivo, resultado observado y resultado esperado.
2. Explica qué propiedad varió en el experimento y qué atributos quedaron invariantes.
3. Identifica una inferencia que sería inválida en infraestructura real; indica qué evidencia autorizada faltaría.
4. Adjunta la evidencia mínima y distingue resultados negativos, ausencia de dato y ejecución fallida.
5. No modificar el entorno: conserva el fixture original; los sockets propios se cierran al terminar. Si deseas experimentar, hazlo en una copia local sin datos reales.
