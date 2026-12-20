# Laboratorio R — ML-KEM real y rechazo implícito

[Índice](../README.md) · [Teoría](../17-ml-kem.md) · [Código fuente](../codigo/pq_kem.py)

**Objetivo:** Verificar encapsulación/decapsulación, diferencias de tamaños y ciphertext alterado.

## Alcance y preparación

Desde la carpeta del módulo, usa ambiente propio aislado y Python 3.12 con cryptography 50.0.0. Para CMS/PDF/TSA/PQ se requiere OpenSSL 3.5 con los algoritmos probados; Poppler pdfsig es opcional y solo comprueba matemática de fixtures PDF. No hay red, claves reales, credenciales, documentos de trabajo ni raíces instaladas. El laboratorio crea datos sintéticos; las privadas y secretos de CLI se crean bajo directorio temporal privado, umask 077, se eliminan al finalizar, sin garantía de borrado forense.

## Paso 1 — Ejecutar y leer

```bash
python3 -B codigo/pq_kem.py
```

Inspecciona el código: relaciona entrada, control de formato/estado/algoritmo y verificación con teoria. Las salidas se limitan a metadatos, vectores públicos o resultados; no imprimir material privado.

## Paso 2 — Reproducir evidencia

En Linux abre PYTHONPATH=codigo python3 -B y pega el siguiente bloque; alternativamente guárdalo localmente en un archivo de aula y ejecútalo con ese PYTHONPATH.

```python
from pq_kem import demo,ALGS
for alg,length in ALGS.items():
    result=demo(alg)
    assert result==(length,32,True,True,True)
    print(alg,result)
```

**Resultado esperado (comprobado en Linux de referencia):** ct 768/1088/1568; secreto 32 bytes; modificado de igual longitud retorna secreto diferente, truncado falla.

## Paso 3 — Variación y decisión

Explica por qué API decap exitosa no autentica peer ni ciphertext. No imprimir secretes ni claves; solo bool y longitud.

Registra cada hipótesis, resultado esperado/observado, versión de herramientas y propiedad probada. Si una comparación falla, revisa entorno, perfil, datos y límites; no cambies verificación para hacerla pasar. No publiques artefactos privados. La aceptación de este laboratorio requiere resultado positivo y al menos una negativa explicada cuando corresponde.

## Cierre y regresión

Finaliza el intérprete; los contextos temporales propios se cierran automáticamente. Corre python3 -B -m unittest discover -s tests -v. Si herramienta no soporta algoritmo, registra pendiente de plataforma y prepara ambiente compatible propio; no afirmar aprobación de esa práctica.
