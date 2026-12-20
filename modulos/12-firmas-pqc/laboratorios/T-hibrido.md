# Laboratorio T — Firma dual y política AND

[Índice](../README.md) · [Teoría](../18-ml-dsa.md) · [Código fuente](../codigo/hibrido.py)

**Objetivo:** Demostrar ausencia de fallback a clásico únicamente.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/hibrido.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from hibrido import demo
for case,want in ('valid',(True,True,True)),('classical',(False,True,False)),('pq',(True,False,False)),('missing',(True,False,False)),('wrong-context',(False,False,False)),('wrong-pub',(True,False,False)):
    assert demo(case)==want
    print(case,want)
```

**Resultado esperado (comprobado en Linux de referencia):** Solo las dos firmas correctas sobre mismo contexto pasan.

## Paso 3 — Variación y decisión

Dibuja matriz AND vs OR; no confundir dos firmas con un formato híbrido estándar. No implementar composición propia de producción.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
