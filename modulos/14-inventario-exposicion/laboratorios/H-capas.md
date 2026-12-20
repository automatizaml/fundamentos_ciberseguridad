# Laboratorio H — Composición de controles en capas

[Volver al módulo](../README.md) · [Código original](../codigo/capas.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

El modelo considera todos los pasos necesarios de un único perfil declarado. Una evidencia ausente o vencida deja el resultado desconocido salvo denegación vigente. La decisión de aplicación es independiente de L4. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/capas.py
```

Resultado registrado:

```text
{'l4': 'permite', 'aplicacion': 'deniega', 'capas': {'ruta': 'permite', 'perimetro': 'permite', 'host': 'permite', 'traduccion': 'permite', 'bind': 'permite'}}
```

## Experimento controlado

Elimina una capa o marca todas vencidas. Luego cambia solamente la aplicación de deniega a permite y observa que L4 permanece.

```bash
PYTHONPATH=codigo python3 -B -c "import capas as m; assert m.alcance_l4(m.ejemplo()[:-1])[0]==m.Estado.DESCONOCIDO; assert m.evaluar(m.ejemplo(),m.Estado.DENIEGA)['l4']=='permite'"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k CapasTest -v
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
