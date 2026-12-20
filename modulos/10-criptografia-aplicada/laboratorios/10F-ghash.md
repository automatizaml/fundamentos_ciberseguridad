# Laboratorio 10-F — GHASH y vector AES-GCM

[Índice](../README.md) · [Teoría](../08-gcm.md) · [Programa](../codigo/gcm_campo.py)

**Objetivo medible:** derivar tag para vector público y comprobar con biblioteca independiente.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. Calcula X1, X2 para A vacío y ciphertext 16 bytes. GHASH es matemática, no AES-GCM real. En prueba de biblioteca se usa exclusivamente vector conocido.

## Paso 1: programa y predicción

```bash
python3 -B codigo/gcm_campo.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from gcm_campo import mul,vector
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
assert mul(1<<127,123)==123
assert mul(123,987)==mul(987,123)
y,t=vector()
r=AESGCM(bytes(16)).encrypt(bytes(12),bytes(16),b'')
assert y=='f38cbb1ad69223dcc3457ae5b6b0f885'
assert r.hex()=='0388dace60b6a392f328c2b971b2fe78'+t
print('tag vector:',t)
```

## Paso 3: interpretación y extensión

**Resultado esperado:** GHASH f38c…f885; tag ab6e…bddf. El vector fijo no se reutiliza para datos reales.

Explica orden de bits, identidad 1<<127 y por qué longitudes van en bits BE.

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
