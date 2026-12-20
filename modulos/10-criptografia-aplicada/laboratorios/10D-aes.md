# Laboratorio 10-D — Primera ronda AES-128

[Índice](../README.md) · [Teoría](../06-aes.md) · [Programa](../codigo/aes_ronda.py)

**Objetivo medible:** calcular S-box, MixColumns y primera expansión; estado en orden columna.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. Usa solo el vector público fijo. Calcula a mano xtime(0x80), 0x53→0xed y primer byte de MixColumns. La función no cifra mensajes.

## Paso 1: programa y predicción

```bash
python3 -B codigo/aes_ronda.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from aes_ronda import gf_mul,sbox,trace
assert gf_mul(0x80,2)==0x1b
assert gf_mul(0x57,0x83)==0xc1
assert sbox(0x53)==0xed
a,b,c,d,k,r=trace()
assert d.hex()=='5f72641557f5bc92f7be3b291db9f91a'
assert k.hex()=='d6aa74fdd2af72fadaa678f1d6ab76fe'
assert r.hex()=='89d810e8855ace682d1843d8cb128fe4'
print(r.hex())
```

## Paso 3: interpretación y extensión

**Resultado esperado:** Resultado de ronda 89d810…fe4; no es ciphertext final.

Localiza la operación no lineal y las de difusión. Por qué AddRoundKey se puede invertir y qué diferencia hay entre bloque y clave.

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
