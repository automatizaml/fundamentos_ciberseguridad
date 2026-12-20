# Laboratorio I — SG y ACL simbólicas

[Volver al módulo](../README.md) · [Código original](../codigo/cloud.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

Los SG agregan reglas de permiso; la ACL de aula ordena sus reglas. Son políticas simbólicas, no llamadas AWS ni comprobaciones de tráfico. Una colección incompleta no permite inferir rechazo por defecto. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/cloud.py
```

Resultado registrado:

```text
('permite', 'deniega', 'desconocido')
```

## Experimento controlado

Crea dos reglas de aula para el mismo perfil con órdenes distintos y comprueba primera coincidencia. Evalúa el mismo perfil con colección incompleta.

```bash
PYTHONPATH=codigo python3 -B -c "import cloud as m; a=m.Regla('A','gestion','tcp',22,22,False,10); b=m.Regla('B','gestion','tcp',22,22,True,20); assert m.acl([b,a],'gestion','tcp',22)==m.Decision.DENIEGA; assert m.sg([],'gestion','tcp',22,False)==m.Decision.DESCONOCIDO"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k CloudTest -v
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
