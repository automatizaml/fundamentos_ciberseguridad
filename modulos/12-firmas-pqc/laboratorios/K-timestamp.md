# Laboratorio K — Sello de tiempo RFC 3161 local

[Índice](../README.md) · [Teoría](../11-sellado-tiempo.md) · [Código fuente](../codigo/timestamp.py)

**Objetivo:** Validar consulta y mensaje, distinguir nonce y confianza de TSA.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/timestamp.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from timestamp import demo,prepare,verify
from aula import workspace
from pki_firma import build
assert demo()==(True,True,False,False,False)
with workspace() as p:
    prepare(p,build())
    assert verify(p,'req.tsq') and verify(p,'doc.bin')
    assert (p/'resp.tsr').stat().st_size>0
assert not p.exists()
print('respuesta local verificada')
```

**Resultado esperado (comprobado en Linux de referencia):** Dos éxitos y tres rechazos: datos alterados, nonce distinto y raíz ajena.

## Paso 3 — Variación y decisión

Lee config TSA y OID reservado; no hay servicio externo ni reloj acreditado. Explica -queryfile y -data, genTime no es momento exacto de aceptación.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
