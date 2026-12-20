# Laboratorio P — Paquete y manifiesto de preservación

[Índice](../README.md) · [Teoría](../15-auditoria-archivo.md) · [Código fuente](../codigo/archivo.py)

**Objetivo:** Detectar omisiones y alteraciones en conjunto de evidencia.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/archivo.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from archivo import seal,check,manifest
from firmas import key
from aula import MENSAJE
k=key('Ed25519');f={'documento.bin':MENSAJE,'informe.json':b'{}'}
a=seal(k,f)
assert check(k.public_key(),f,a)
assert not check(k.public_key(),{'documento.bin':MENSAJE},a)
assert not check(k.public_key(),f|{'informe.json':b'false'},a)
assert not check(k.public_key(),f|{'firma.der':b'extra'},a)
print('paquete y tres rechazos')
```

**Resultado esperado (comprobado en Linux de referencia):** Hash y manifest no convierten informe en verdad ni reemplazan validación individual.

## Paso 3 — Variación y decisión

Diseña exportación de original, certificado, token y reporte. Prueba orden distinto. No extraer archivos ajenos ni usar datos de negocios.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
