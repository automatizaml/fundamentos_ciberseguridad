# Laboratorio Q — Anillo negacíclico y compresión

[Índice](../README.md) · [Teoría](../17-ml-kem.md) · [Código fuente](../codigo/reticulo.py)

**Objetivo:** Reproducir operaciones de juguete y error circular.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/reticulo.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from reticulo import mul,add,error,compress,decompress
assert mul((0,0,0,1),(0,1,0,0))==(16,0,0,0)
assert mul((1,2,0,0),(3,4,0,0))==(3,10,8,0)
assert [error(d) for d in (4,10,11)]==[104,2,1]
assert 0<=compress(3328,4)<16
print('álgebra y rounding')
```

**Resultado esperado (comprobado en Linux de referencia):** x^4 ≡ −1 en juguete; error circular máximo de coeficiente [104,2,1].

## Paso 3 — Variación y decisión

No implementar keygen/KEM de juguete; q=17, n=4 no tienen seguridad. El error de un coeficiente no es probabilidad de fallo del esquema.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
