# Laboratorio I — ESS y vinculación del certificado

[Índice](../README.md) · [Teoría](../08-cms-cades.md) · [Código fuente](../codigo/cades.py)

**Objetivo:** Contrastar requisito de atributo ESS y firma CMS general.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/cades.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from cades import sign_der,verify_der
from cms import sign
from pki_firma import build
from aula import MENSAJE,flip
l=build();c=sign_der(l,MENSAJE)
assert verify_der(l,MENSAJE,c)
assert not verify_der(l,flip(MENSAJE),c)
assert not verify_der(l,MENSAJE,sign(l.signer,MENSAJE))
print('perfil ESS exigido')
```

**Resultado esperado (comprobado en Linux de referencia):** OpenSSL -cades exige vínculo de certificado; CMS simple sin ESS rechazado por este perfil.

## Paso 3 — Variación y decisión

No confundir comprobación ESS con conformidad CAdES-B-B o PAdES. Explica qué parte se autentica con signedAttrs.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
