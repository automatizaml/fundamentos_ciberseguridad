# Laboratorio F — JWS compacto con política Ed25519

[Índice](../README.md) · [Teoría](../06-jws.md) · [Código fuente](../codigo/jws.py)

**Objetivo:** Verificar signing input, alg fijo, clave y base64url canónico.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/jws.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from jws import create,check,b64
from firmas import key
k=key('Ed25519');token=create(k,{'id':'A-1','rev':1})
assert check(k.public_key(),token)
h,p,s=token.split(b'.')
assert not check(k.public_key(),b64(b'{"alg":"none"}')+b'.'+p+b'.'+s)
assert not check(k.public_key(),h+b'.'+b64(b'{"id":"B-1","rev":1}')+b'.'+s)
assert not check(k.public_key(),token+b'=')
print('JWS y tres negativas')
```

**Resultado esperado (comprobado en Linux de referencia):** Solo perfil permitido valida; alg cambiado, payload cambiado y padding fallan.

## Paso 3 — Variación y decisión

Explica por qué decode base64 no requiere clave y no autoriza operación. No crear ni modificar JWT reales.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
