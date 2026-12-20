# Laboratorio G — Publicaciones declaradas Docker

[Volver al módulo](../README.md) · [Código original](../codigo/publicaciones.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

El puerto interno y el puerto del host son atributos separados. La intención loopback de una publicación no demuestra alcance efectivo; considera modo, configuración y versión del motor. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/publicaciones.py
```

Resultado registrado:

```text
('intencion_loopback', 'intencion_todas_interfaces', 'posible')
```

## Experimento controlado

Compara misma publicación TCP con otra UDP, y el mismo host con otro host. Cambia solo objetos de aula.

```bash
PYTHONPATH=codigo python3 -B -c "import publicaciones as m; from dataclasses import replace; a=m.Publicacion('H1','api','tcp','127.0.0.1',8080,80); assert m.solapamiento(a,replace(a,protocolo='udp'))=='no'; assert m.solapamiento(a,replace(a,ip_host='0.0.0.0'))=='posible'"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k PublicacionesTest -v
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
