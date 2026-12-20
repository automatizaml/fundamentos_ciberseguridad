# Laboratorio N — Impacto de cambios y continuidad

[Volver al módulo](../README.md) · [Código original](../codigo/dependencias.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

Las aristas consumidor→dependencia sirven para recorrer dependientes de un componente autorizado ante un cambio. Se evita repetir nodos y se identifica a responsables de los consumidores esenciales. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/dependencias.py
```

Resultado registrado:

```text
{'consumidores': ('api', 'portal'), 'esenciales': ('api', 'portal'), 'dueños': ('app',)}
```

## Experimento controlado

Introduce un ciclo sintético y verifica que cada consumidor sale una sola vez. Un nodo sin aristas no demuestra independencia real.

```bash
PYTHONPATH=codigo python3 -B -c "import dependencias as m; n=[m.Nodo('a','equipo',True),m.Nodo('b','equipo',False)]; assert m.impacto(n,[('a','b'),('b','a')],'b')['consumidores']==('a',)"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k DependenciasTest -v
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
