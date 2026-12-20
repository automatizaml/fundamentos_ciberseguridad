# Laboratorio C — DER y r||s

[Índice](../README.md) · [Teoría](../03-ecdsa.md) · [Código fuente](../codigo/ecdsa_formato.py)

**Objetivo:** Controlar representación y rango de escalares.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/ecdsa_formato.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from ecdsa_formato import raw,der,N
from cryptography.hazmat.primitives.asymmetric.utils import encode_dss_signature
from firmas import key,sign,verify
from aula import MENSAJE
k=key('ECDSA-P256');s=sign(k,'ECDSA-P256',MENSAJE)
assert len(raw(s))==64 and der(raw(s))==s
assert verify(k.public_key(),'ECDSA-P256',MENSAJE,der(raw(s)))
assert der(raw(encode_dss_signature(128,128))).hex()=='30080202008002020080'
try: raw(encode_dss_signature(N,1))
except ValueError: print('r fuera de rango')
else: raise AssertionError()
```

**Resultado esperado (comprobado en Linux de referencia):** 64 bytes raw, DER variable, 00 inicial para entero positivo 128 y rechazo fuera de rango.

## Paso 3 — Variación y decisión

Usa r=1,s=1 solo como ejemplo de formato. Analiza por qué no acredita una firma aunque retorne DER. No calcular nonces ni claves privadas.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
