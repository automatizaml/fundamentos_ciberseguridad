# Laboratorio 10-O — SHA-3, XOF y representación canónica

[Índice](../README.md) · [Teoría](../03-sha3-shake.md) · [Programa](../codigo/representacion.py)

**Objetivo medible:** comprobar esponja por API, prefijo XOF y ambigüedad de codificación.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. Entradas públicas; la normalización del ejemplo no es JCS. No transformar bytes de un contrato firmado. Rechazar Base64 no canónica para el perfil del laboratorio.

## Paso 1: programa y predicción

```bash
python3 -B codigo/representacion.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from representacion import sha_family,canonical_demo,decode64,xof
assert sha_family(b'abc')['sha3_256']=='3a985da74fe225b2045c172d6bd390bd855f086e3e9d525b46bfe24511431532'
assert xof(b'abc',16)==xof(b'abc',32)[:16]
assert canonical_demo()==(True,True,True,True)
assert decode64(b'YQ==')==b'a'
try: decode64(b'YR==')
except ValueError: print('forma no canonica rechazada')
else: raise AssertionError('base64')
```

## Paso 3: interpretación y extensión

**Resultado esperado:** SHA-3 y SHAKE correctos, igualdad lógica no equivale a bytes iguales.

Cuantifica salida hexadecimal y Base64 de 32 bytes; explica por qué XOF de 100 bytes no implica 800 bits de seguridad.

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
