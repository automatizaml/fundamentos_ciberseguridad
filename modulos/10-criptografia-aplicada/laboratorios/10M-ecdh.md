# Laboratorio 10-M — X25519 + HKDF y mensaje local

[Índice](../README.md) · [Teoría](../14-x25519.md) · [Programa](../codigo/intercambio.py)

**Objetivo medible:** reproducir acuerdo, vincular transcript y rechazar entrada nula.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. Dos participantes en memoria sin servicio ni red, claves efímeras. No publicar secret ni privadas. No implementar autenticación casera.

## Paso 1: programa y predicción

```bash
python3 -B codigo/intercambio.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from intercambio import exchange_demo,pub,context,session
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
a,b=X25519PrivateKey.generate(),X25519PrivateKey.generate()
c=context(pub(a),pub(b));s=bytes(32) # salt de prueba publico
assert session(a,pub(b),s,c)==session(b,pub(a),s,c)
assert session(a,pub(b),s,c)!=session(a,pub(b),s,context(pub(b),pub(a)))
try: session(a,bytes(32),s,c)
except ValueError: print('entrada nula rechazada')
else: raise AssertionError('entrada nula')
assert exchange_demo()==(True,True)
```

## Paso 3: interpretación y extensión

**Resultado esperado:** Coincidencia bajo mismo contexto y rechazo de nulo; no demuestra identidad.

Explica de dónde obtiene cada parte una pública auténtica en TLS/HPKE. ¿Qué papel tiene el KDF y qué no prueba?

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
