# Laboratorio G — Certificados firmante y TSA

[Índice](../README.md) · [Teoría](../07-pki-firmantes.md) · [Código fuente](../codigo/pki_firma.py)

**Objetivo:** Distinguir ancla, hoja de firma y hoja TSA.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/pki_firma.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from pki_firma import build,fingerprint
from cryptography import x509
from cryptography.x509.oid import ExtendedKeyUsageOID
l=build();l.signer.cert.verify_directly_issued_by(l.root.cert)
l.tsa.cert.verify_directly_issued_by(l.root.cert)
assert l.root.cert.extensions.get_extension_for_class(x509.BasicConstraints).value.ca
a=l.signer.cert.extensions.get_extension_for_class(x509.ExtendedKeyUsage)
t=l.tsa.cert.extensions.get_extension_for_class(x509.ExtendedKeyUsage)
assert ExtendedKeyUsageOID.EMAIL_PROTECTION in a.value
assert t.critical and list(t.value)==[ExtendedKeyUsageOID.TIME_STAMPING]
assert fingerprint(l.signer.cert)!=fingerprint(l.tsa.cert)
print('roles separados')
```

**Resultado esperado (comprobado en Linux de referencia):** Raíz CA, dos hojas distintas, TSA EKU crítica y dedicada.

## Paso 3 — Variación y decisión

Verificación directa no establece confianza del sistema ni control exclusivo. Consulta Chain del módulo 11 y CMS de H; no instalar ancla.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
