# Laboratorio D — Ed25519, vector RFC 8032

[Índice](../README.md) · [Teoría](../04-eddsa.md) · [Código fuente](../codigo/edwards.py)

**Objetivo:** Reproducir vector público completo y determinismo de la variante pura.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/edwards.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from edwards import demo
from firmas import key,sign,verify
assert demo()==(True,True,True,False)
k=key('Ed25519');a=sign(k,'Ed25519',b'aula');b=sign(k,'Ed25519',b'aula')
assert a==b and len(a)==64
assert not verify(k.public_key(),'Ed25519',b'otra',a)
print('vector público y determinismo comprobados')
```

**Resultado esperado (comprobado en Linux de referencia):** Pública/firma completas coinciden con RFC, mensaje cambiado se rechaza.

## Paso 3 — Variación y decisión

Distingue semilla del vector publicada y clave efímera. Ed25519 pura sobre hash de documento no equivale a Ed25519ph.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
