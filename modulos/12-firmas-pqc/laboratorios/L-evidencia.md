# Laboratorio L — Manifiesto y sello de servicio

[Índice](../README.md) · [Teoría](../14-flujo-documental.md) · [Código fuente](../codigo/evidencia.py)

**Objetivo:** Vincular contenido, actor y tenant a un contexto firmado.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/evidencia.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from evidencia import manifest,binding,validate
from firmas import key,sign
from aula import MENSAJE,flip
k=key('Ed25519');m=manifest('A','D-001',1,'usuario-A',MENSAJE)
s=sign(k,'Ed25519',binding(m));p=k.public_key()
assert validate(p,m,s,MENSAJE,'A','D-001','usuario-A',1)
assert not validate(p,m,s,MENSAJE,'B','D-001','usuario-A',1)
assert not validate(p,m,s,flip(MENSAJE),'A','D-001','usuario-A',1)
assert not validate(p,m,s,MENSAJE,'A','D-001','usuario-A',2)
assert not validate(p,m|{'consent_text':'v2'},s,MENSAJE,'A','D-001','usuario-A',1)
print('contexto firmado y negativas')
```

**Resultado esperado (comprobado en Linux de referencia):** La firma del servicio no es firma digital del actor; cambios en digest, tenant, revisión y texto fallan.

## Paso 3 — Variación y decisión

Identifica qué evidencia debería asociarse al acto en sistema real sin registrar datos personales innecesarios. No tratar time_claim como TSA.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
