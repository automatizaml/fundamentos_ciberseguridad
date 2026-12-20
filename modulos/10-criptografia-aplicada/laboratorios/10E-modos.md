# Laboratorio 10-E — Patrones de modos y padding

[Índice](../README.md) · [Teoría](../07-modos-bloques.md) · [Programa](../codigo/modos.py)

**Objetivo medible:** comprobar que ECB revela igualdad de bloques y que ausencia de igualdad no implica autenticación.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. Datos, clave e IV son públicos y constantes, solo para esta prueba. No adaptar a cifrado. No usar openssl enc como AEAD. Compara n=15,16,17.

## Paso 1: programa y predicción

```bash
python3 -B codigo/modos.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from modos import demo,padding_demo
r=demo()
assert r['ECB']==[True,True,True]
assert r['CBC']==r['CTR']==[True,False,False]
assert padding_demo(15)[-1:]==bytes([1])
assert padding_demo(16)[-16:]==bytes([16])*16
assert padding_demo(17)[-15:]==bytes([15])*15
print(r)
```

## Paso 3: interpretación y extensión

**Resultado esperado:** ECB conserva igualdad. CBC/CTR no la revelan aquí, pero no autentican.

Explica dependencia de bloque anterior en CBC y por qué CTR no necesita padding. Propón migrar legado con formato explícito.

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
