# Laboratorio E — Representación canónica y contexto

[Índice](../README.md) · [Teoría](../05-canonizacion.md) · [Código fuente](../codigo/canon.py)

**Objetivo:** Rechazar entradas ambiguas y proteger campos mediante framing.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/canon.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from canon import canonical,parse,frame
assert canonical({'b':2,'a':1})==b'{"a":1,"b":2}'
assert canonical(parse(b' { "b" : 2, "a" : 1 } '))==b'{"a":1,"b":2}'
assert frame(b'doc-v1',b'ab',b'c')!=frame(b'doc-v1',b'a',b'bc')
for bad in (b'{"a":1,"a":2}',b'{"n":1.5}',b'{"n":NaN}'):
    try:parse(bad)
    except ValueError:print('rechazo de perfil')
    else:raise AssertionError()
```

**Resultado esperado (comprobado en Linux de referencia):** Dos JSON equivalentes se canonizan igual; duplicados y floats no admitidos.

## Paso 3 — Variación y decisión

Cambia domain o añade campo: bytes protegidos distintos. No confundas el perfil ASCII con JCS completo ni lo uses para texto real.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
