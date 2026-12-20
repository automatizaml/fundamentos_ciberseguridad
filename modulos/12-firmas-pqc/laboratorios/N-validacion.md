# Laboratorio N — Estado histórico y política

[Índice](../README.md) · [Teoría](../12-validacion-historica.md) · [Código fuente](../codigo/validacion.py)

**Objetivo:** Diferenciar inválida e indeterminada; fecha de referencia.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/validacion.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from validacion import Evidence,Status,assess
from dataclasses import replace
e=Evidence()
assert assess(e)==Status.VALID
assert assess(replace(e,time_trusted=False))==Status.INDETERMINATE
assert assess(replace(e,revoked_at=40))==Status.INVALID
assert assess(replace(e,revoked_at=70))==Status.VALID
assert assess(replace(e,coverage=False))==Status.INVALID
print('tabla histórica simplificada')
```

**Resultado esperado (comprobado en Linux de referencia):** Expirado hoy no impide evaluar histórica si la política y evidencia lo permiten; falta tiempo produce indeterminado.

## Paso 3 — Variación y decisión

Introduce ausencia de revocación conocida. Discute invalidityDate, compromiso previo y política; el modelo no resuelve casos reales.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
