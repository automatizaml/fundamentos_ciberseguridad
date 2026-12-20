# Laboratorio J — Rutas declaradas y autorización

[Volver al módulo](../README.md) · [Código original](../codigo/proxy.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

El catálogo de rutas se contrasta con un catálogo de servicios; el modelo identifica referencias ausentes y autenticación no declarada para zona de gestión. No prueba el proxy ni infiere coincidencia real de prefijos. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/proxy.py
```

Resultado registrado:

```text
{'R1': [], 'R2': ['servicio_no_inventariado', 'autenticacion_no_declarada']}
```

## Experimento controlado

Agrega el servicio ausente en la lista ficticia. El aviso de autenticación permanece mientras la ruta no documente la decisión.

```bash
PYTHONPATH=codigo python3 -B -c "import proxy as m; a=m.Ruta('R1','portal.lab.test','/gestion','GET','api','gestion',False); assert 'servicio_no_inventariado' in m.revisar([a],set())['R1']; assert m.revisar([a],{'api'})['R1']==['autenticacion_no_declarada']"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k ProxyTest -v
```

Registro de referencia:
```text
----------------------------------------------------------------------
Ran 6 tests in 0.001s

OK
```

## Entrega y análisis

1. Registra versión de Python, revisión del archivo, resultado observado y resultado esperado.
2. Explica qué propiedad varió en el experimento y qué atributos quedaron invariantes.
3. Identifica una inferencia que sería inválida en infraestructura real; indica qué evidencia autorizada faltaría.
4. Adjunta la evidencia mínima y distingue resultados negativos, ausencia de dato y ejecución fallida.
5. No modificar el entorno: conserva el fixture original; los sockets propios se cierran al terminar. Si deseas experimentar, hazlo en una copia local sin datos reales.
