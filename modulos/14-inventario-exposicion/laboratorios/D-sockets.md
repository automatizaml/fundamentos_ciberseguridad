# Laboratorio D — Sockets propios TCP y UDP en ejecución

[Volver al módulo](../README.md) · [Código original](../codigo/socket_local.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

El programa crea sockets 127.0.0.1 con puerto asignado por el kernel; no conecta, no envía ni recibe datos. Comprueba el inode de su descriptor y consulta exclusivamente la fila propia. El filtro ss contiene solo su endpoint efímero. TCP escucha (0A) y UDP está ligado (07), sin aceptar conexiones TCP. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/socket_local.py
```

Resultado registrado:

```text
{'tcp': {'loopback': True, 'coincide': True, 'acepta': True, 'estado_kernel': '0A', 'ss_coincide': True}, 'udp': {'loopback': True, 'coincide': True, 'acepta': False, 'estado_kernel': '07', 'ss_coincide': True}}
```

## Experimento controlado

Ejecuta dos veces: no registres el puerto aleatorio, solo las propiedades observables. Contrasta aceptación TCP frente a UDP y registra si ss estuvo disponible.

```bash
PYTHONPATH=codigo python3 -B -c "import socket_local as m; r=m.ejecutar(); assert r['tcp']['acepta'] and not r['udp']['acepta']; assert all(v['loopback'] and v['coincide'] for v in r.values())"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k SocketTest -v
```

Registro de referencia:
```text
----------------------------------------------------------------------
Ran 5 tests in 0.008s

OK
```

## Entrega y análisis

1. Registra versión de Python, revisión del archivo, resultado observado y resultado esperado.
2. Explica qué propiedad varió en el experimento y qué atributos quedaron invariantes.
3. Identifica una inferencia que sería inválida en infraestructura real; indica qué evidencia autorizada faltaría.
4. Adjunta la evidencia mínima y distingue resultados negativos, ausencia de dato y ejecución fallida.
5. No modificar el entorno: conserva el fixture original; los sockets propios se cierran al terminar. Si deseas experimentar, hazlo en una copia local sin datos reales.
