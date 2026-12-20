# Laboratorio K — Metadatos de certificados

[Volver al módulo](../README.md) · [Código original](../codigo/certificados.py) · [Pruebas](../tests/test_inventario.py)

## Objetivo y alcance

Compara nombres exactos SAN y tiempo UTC en un registro sintético. No valida firma, confianza, cadena, revocación ni certificado presentado en red. Trabajar únicamente desde la raíz del módulo, con Python 3.12 y los objetos descritos. No sustituirlos por sistemas, direcciones, secretos o datos reales. Solo D utiliza sockets propios; no requiere root y no intercambia tráfico.

## Ejecución inicial

```bash
python3 -B codigo/certificados.py
```

Resultado registrado:

```text
('renovacion_proxima', 'nombre_no_inventariado')
```

## Experimento controlado

Cambia umbral de aviso de 30 a 5 días y después el corte a 11 días más tarde. Distingue identidad y fecha.

```bash
PYTHONPATH=codigo python3 -B -c "import certificados as m; from datetime import timedelta; c=m.ejemplo(); assert m.revisar(c,'portal.lab.test',m.T0,5)=='vigencia_metadata_ok'; assert m.revisar(c,'portal.lab.test',m.T0+timedelta(days=11))=='vencido'"
```

La ausencia de salida y retorno 0 significa que las aserciones se cumplieron. Una excepción o discrepancia requiere revisar el contrato del modelo, no declarar un hallazgo sobre infraestructura.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k CertTest -v
```

Registro de referencia:
```text
----------------------------------------------------------------------
Ran 7 tests in 0.000s

OK
```

## Entrega y análisis

1. Registra versión de Python, revisión del archivo, resultado observado y resultado esperado.
2. Explica qué propiedad varió en el experimento y qué atributos quedaron invariantes.
3. Identifica una inferencia que sería inválida en infraestructura real; indica qué evidencia autorizada faltaría.
4. Adjunta la evidencia mínima y distingue resultados negativos, ausencia de dato y ejecución fallida.
5. No modificar el entorno: conserva el fixture original; los sockets propios se cierran al terminar. Si deseas experimentar, hazlo en una copia local sin datos reales.
