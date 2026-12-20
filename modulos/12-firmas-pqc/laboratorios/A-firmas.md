# Laboratorio A — Tres familias de firma

[Índice](../README.md) · [Teoría](../01-propiedades.md) · [Código fuente](../codigo/firmas.py)

**Objetivo:** Comparar firma matemática, tamaño y rechazo de entradas erróneas.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/firmas.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from firmas import key,sign,verify,demo
from aula import MENSAJE,flip
for alg in ('RSA-PSS','ECDSA-P256','Ed25519'):
    k=key(alg);s=sign(k,alg,MENSAJE)
    assert verify(k.public_key(),alg,MENSAJE,s)
    assert not verify(k.public_key(),alg,flip(MENSAJE),s)
    assert not verify(key(alg).public_key(),alg,MENSAJE,s)
    print(alg,len(s))
```

**Resultado esperado (comprobado en Linux de referencia):** RSA-PSS 256, ECDSA DER variable, Ed25519 64 bytes; los cambios y clave ajena fallan.

## Paso 3 — Variación y decisión

Identifica las entradas de sign y verify. Modifica solo el dato sintético y comprueba rechazo. La pública esperada se obtiene por contexto confiable, no se extrae de un payload. No atribuyas validez jurídica a un booleano.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
