# Laboratorio M — Control de estado e idempotencia

[Índice](../README.md) · [Teoría](../14-flujo-documental.md) · [Código fuente](../codigo/flujo.py)

**Objetivo:** Probar reintentos concurrentes y actos independientes.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/flujo.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from flujo import Workflow
from evidencia import hashhex
from aula import MENSAJE
from concurrent.futures import ThreadPoolExecutor
w=Workflow('A','D-001',MENSAJE,['usuario-A','usuario-B']);d=hashhex(MENSAJE)
def accept(_):return w.accept('A','usuario-A',1,d,'I-1')
with ThreadPoolExecutor(max_workers=4) as ex: results=list(ex.map(accept,range(8)))
assert len({r.event for r in results})==len(w.audit)==1
assert w.status()=='pendiente'
w.accept('A','usuario-B',1,d,'I-1')
assert w.status()=='completo' and len(w.audit)==2
print('reintentos y dos actores')
```

**Resultado esperado (comprobado en Linux de referencia):** 8 solicitudes equivalentes generan un evento; 2 actores completan.

## Paso 3 — Variación y decisión

Prueba revisión distinta o actor fuera de lista y captura ValueError. No extrapolar lock de Python a sistema distribuido: diseñar transacción y restricciones únicas.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
