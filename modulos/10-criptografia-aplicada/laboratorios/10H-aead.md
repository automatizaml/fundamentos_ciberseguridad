# Laboratorio 10-H — AEAD real y verificación negativa

[Índice](../README.md) · [Teoría](../08-gcm.md) · [Programa](../codigo/aead.py)

**Objetivo medible:** usar cifrado autenticado mediante biblioteca con DEK nueva por mensaje.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. Solo datos en memoria del laboratorio. Para cada esquema prueba clave, etiqueta, nonce y contexto incorrectos. Nunca imprimas DEK, nonce real de producción o plaintext sensible. Cambios corresponden a objetos propios creados en este ejercicio.

## Paso 1: programa y predicción

```bash
python3 -B codigo/aead.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from aead import seal_once,open_record
from cryptography.exceptions import InvalidTag
from dataclasses import replace
for alg in ('AES256GCM','CHACHA20POLY1305'):
    k,r=seal_once(alg,b'A',b'01',b'demo')
    assert len(r.ciphertext)==20
    assert open_record(k,r,b'A',b'01')==b'demo'
    for rr,tenant in ((r,b'B'),(replace(r,ciphertext=bytes([r.ciphertext[0]^1])+r.ciphertext[1:]),b'A')):
        try: open_record(k,rr,tenant,b'01')
        except InvalidTag: pass
        else: raise AssertionError('fallo esperado')
    print(alg,'recuperación y rechazo correctos')
```

## Paso 3: interpretación y extensión

**Resultado esperado:** Cada ciphertext es 4+16=20 bytes, rechazos por tag/AAD; resultados no dependen del azar de la clave.

¿Por qué descifrar dos veces el mismo sobre válido no equivale a prevención replay? Diseña validación de versión lógica.

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
