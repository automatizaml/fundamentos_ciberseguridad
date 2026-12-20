# Laboratorio H — CMS attached y detached

[Índice](../README.md) · [Teoría](../08-cms-cades.md) · [Código fuente](../codigo/cms.py)

**Objetivo:** Verificar firma, contenido y política de confianza.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/cms.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from cms import sign,verify
from pki_firma import build
from aula import MENSAJE,flip
l=build()
s=sign(l.signer,MENSAJE)
assert verify(l.root.cert,l.signer.cert,s,MENSAJE)
assert not verify(l.root.cert,l.signer.cert,s,flip(MENSAJE))
assert not verify(build().root.cert,l.signer.cert,s,MENSAJE)
assert not verify(l.root.cert,l.tsa.cert,s,MENSAJE)
a=sign(l.signer,MENSAJE,False)
assert verify(l.root.cert,l.signer.cert,a,MENSAJE,False)
print('attached y detached verificadas')
```

**Resultado esperado (comprobado en Linux de referencia):** Se comprueba ancla, cert fijado y payload exacto; alteración, raíz y pin ajenos fallan.

## Paso 3 — Variación y decisión

Inspecciona args de cms.py: -binary, -content solo detached, -purpose smimesign, -signer. No uses flags de omisión de validación.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
