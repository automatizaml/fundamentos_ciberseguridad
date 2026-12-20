# Laboratorio U — Presupuesto y priorización PQ

[Índice](../README.md) · [Teoría](../20-migracion.md) · [Código fuente](../codigo/migracion.py)

**Objetivo:** Calcular impacto de tamaños y escenarios sin predecir fecha CRQC.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/migracion.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from migracion import Asset,priority,sig_budget,base64_size
a=Asset('archivo aula',8,3,12)
assert priority(a,10)==(1,5)
assert priority(a,15)==(0,0)
assert sig_budget('ML-DSA-65',365000,2)==2415570000
assert base64_size(3309)==4412
print('capacidad y escenarios')
```

**Resultado esperado (comprobado en Linux de referencia):** Brechas 1/5 años en hipótesis H=10; 2.415.570.000 bytes crudos/año para ML-DSA-65.

## Paso 3 — Variación y decisión

Agrega firmas duales, DER/PKI y tres copias; distingue bytes y GiB. Explica por qué horizonte no es pronóstico.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
