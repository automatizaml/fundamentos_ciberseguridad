# Laboratorio F — DNS sintético, TTL y nombres

[Volver al módulo](../README.md) · [Código original](../codigo/dns_fixture.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

El fixture contiene registros A, AAAA y CNAME; los tiempos representan el reloj del ejemplo, no el reloj de red. Un AAAA vencido no demuestra que el nombre no tiene IPv6. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/dns_fixture.py
```

Resultado registrado:

```text
(('conocido', ('192.0.2.10',)), ('vencido_familia', ()), ('vencido', ()))
```

## Experimento controlado

Compara A y AAAA en t=20 y t=30. La ausencia de dato no equivale a NXDOMAIN; no se emite ninguna consulta real.

```bash
PYTHONPATH=codigo python3 -B -c "import dns_fixture as m; r=m.ejemplo(); assert m.resolver(r,'portal.lab.test',20)[0]=='conocido'; assert m.resolver(r,'portal.lab.test',30,'AAAA')[0]=='vencido_familia'"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k DNSTest -v
```

Registro de referencia:
```text
----------------------------------------------------------------------
Ran 11 tests in 0.001s

OK
```

## Entrega y análisis

1. Registra versión de Python, revisión del archivo, resultado observado y resultado esperado.
2. Explica qué propiedad varió en el experimento y qué atributos quedaron invariantes.
3. Identifica una inferencia que sería inválida en infraestructura real; indica qué evidencia autorizada faltaría.
4. Adjunta la evidencia mínima y distingue resultados negativos, ausencia de dato y ejecución fallida.
5. No modificar el entorno: conserva el fixture original; los sockets propios se cierran al terminar. Si deseas experimentar, hazlo en una copia local sin datos reales.
