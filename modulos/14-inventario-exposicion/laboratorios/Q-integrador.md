# Laboratorio Q — Portal documental: inventario completo de aula

[Volver al módulo](../README.md) · [Código original](../codigo/integrador.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

Desde un JSON fijo, el programa integra esperado, observado, cobertura, deriva y capas. El perfil API cambió, BD no fue observada y el perímetro está vencido. No adjudica exposición ni propone rutas de ataque. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/integrador.py
```

Resultado registrado:

```text
{"alcance_modelado": "desconocido", "cubiertos": 1, "deriva": {"actual_desconocido": [["VM2", "DB", "bd"]], "cambiados": [["VM1", "APP", "api"]], "iguales": [["VM1", "HOST", "proxy"]], "nuevos": [], "previo_desconocido": [], "retirados_observados": []}, "discrepancias": [["VM1", "APP", "api"]], "sin_observacion": [["VM2", "DB", "bd"]], "universo": 3}
```

## Experimento controlado

Inspecciona el JSON de salida. Añade en una copia de trabajo una revisión de los tres registros con evidencias frescas y explica qué condiciones faltan para mejorar la cobertura; no sustituyas el fixture de referencia.

```bash
PYTHONPATH=codigo python3 -B -c "import integrador as m; r=m.ejecutar(); assert r['cubiertos']==1 and r['universo']==3; assert r['alcance_modelado']=='desconocido'; assert r['sin_observacion']==(('VM2','DB','bd'),)"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k IntegracionTest -v
```

Registro de referencia:
```text
----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK
```

## Entrega y análisis

1. Registra versión de Python, revisión del archivo, resultado observado y resultado esperado.
2. Explica qué propiedad varió en el experimento y qué atributos quedaron invariantes.
3. Identifica una inferencia que sería inválida en infraestructura real; indica qué evidencia autorizada faltaría.
4. Adjunta la evidencia mínima y distingue resultados negativos, ausencia de dato y ejecución fallida.
5. No modificar el entorno: conserva el fixture original; los sockets propios se cierran al terminar. Si deseas experimentar, hazlo en una copia local sin datos reales.
