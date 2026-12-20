# Laboratorio B — Codificación EMSA-PSS

[Índice](../README.md) · [Teoría](../02-rsa-pss.md) · [Código fuente](../codigo/pss.py)

**Objetivo:** Explicar padding y máscara a partir de una firma propia.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/pss.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from firmas import key,sign,verify
from pss import inspect,mgf
from aula import MENSAJE,flip
k=key('RSA-PSS');s=sign(k,'RSA-PSS',MENSAJE)
assert len(s)==256 and inspect(k.public_key(),MENSAJE,s)
assert verify(k.public_key(),'RSA-PSS',MENSAJE,s)
assert not inspect(k.public_key(),flip(MENSAJE),s)
assert len(mgf(b'publico',33))==33
print('estructura PSS y biblioteca verificadas')
```

**Resultado esperado (comprobado en Linux de referencia):** En RSA 2048 el EM mide 256 bytes; MGF1 para 33 bytes usa dos bloques.

## Paso 3 — Variación y decisión

Calcula PS=190, DB=223 para el perfil. Trunca una firma propia y comprueba fallback False. El inspector es didáctico, no reemplaza biblioteca ni mide canales laterales.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
