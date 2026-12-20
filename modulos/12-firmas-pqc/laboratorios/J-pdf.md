# Laboratorio J — PDF real y ByteRange

[Índice](../README.md) · [Teoría](../09-pdf.md) · [Código fuente](../codigo/pdf_firma.py)

**Objetivo:** Construir dos PDFs de aula y verificar sus bytes y CMS.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/pdf_firma.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from pdf_firma import template,build_pdf,check,ranges,poppler_math
from pki_firma import build
l=build()
for profile in ('cms','cades'):
    buf=build_pdf(l,profile);_,br=template(profile)
    assert check(l,buf,profile)
    assert len(ranges(buf,br))==len(buf)-(br[2]-br[1])
    assert not check(l,buf.replace(b'Acta sintetica',b'Acta modificad',1),profile)
    assert not check(l,buf+b'\n',profile)
    print(profile,br,poppler_math(buf))
```

**Resultado esperado (comprobado en Linux de referencia):** PDF de 17364 bytes en perfil probado; verificación y PDFsig (si disponible) positivos, cambios rechazados.

## Paso 3 — Variación y decisión

Calcula c=N−b y longitud firmada=a+c. Distingue PDFsig -nocert de verificación de confianza realizada por wrapper. No validar otros archivos con este parser de plantilla fija ni crear PDF productivos.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
