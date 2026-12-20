# Laboratorio O — Prueba de inclusión y checkpoint

[Índice](../README.md) · [Teoría](../15-auditoria-archivo.md) · [Código fuente](../codigo/merkle.py)

**Objetivo:** Probar inclusión y límite de raíz sin tamaño.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/merkle.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from merkle import proof,root,verify,checkpoint
x=[b'alta',b'aceptacion',b'cierre'];r=root(x);p=proof(x,1)
assert verify(x[1],1,3,p,r)
assert not verify(b'otra',1,3,p,r)
assert root(x)==root(x+[x[-1]])
assert checkpoint(x)!=checkpoint(x+[x[-1]])
print('raíz igual en duplicación, checkpoint distinto')
```

**Resultado esperado (comprobado en Linux de referencia):** Prueba 2 hermanos; modificación rechaza; tamaño comprometido distingue conjuntos.

## Paso 3 — Variación y decisión

Explica por qué una ancla independiente es necesaria. No es RFC 9162 ni consistencia append-only.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
