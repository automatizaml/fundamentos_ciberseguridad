# Laboratorio L — Permisos esperados versus observados

[Volver al módulo](../README.md) · [Código original](../codigo/identidades.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

La diferencia de conjuntos revela permisos adicionales y ausentes solo si la cobertura es completa. No captura credenciales ni verifica ejecución de permisos. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/identidades.py
```

Resultado registrado:

```text
{'adicionales': (Permiso(identidad='svc-api', recurso='archivo-lab', accion='borrar'),), 'ausentes': (), 'coinciden': (Permiso(identidad='svc-api', recurso='bd-lab', accion='leer'),), 'completo': True}
```

## Experimento controlado

Simula la observación vacía en cobertura completa e incompleta. Justifica por qué None no equivale a tupla vacía.

```bash
PYTHONPATH=codigo python3 -B -c "import identidades as m; p=[m.Permiso('svc','archivo','leer')]; assert m.comparar(p,[],False)['ausentes'] is None; assert m.comparar(p,[],True)['ausentes']==tuple(p)"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k IdentidadesTest -v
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
