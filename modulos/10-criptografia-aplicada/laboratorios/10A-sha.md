# Laboratorio 10-A — Traza de SHA-256

[Índice](../README.md) · [Teoría](../02-sha256.md) · [Programa](../codigo/sha_traza.py)

**Objetivo medible:** reconstruir padding, palabras y ronda; contrastar contra hashlib.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. Modifica los bytes públicos de longitud 0, 1, 55 y 56. El modelo rechaza 56 porque requiere dos bloques; hashlib sí lo procesa. Compara estados de una ronda y finales, no infieras seguridad por dispersión.

## Paso 1: programa y predicción

```bash
python3 -B codigo/sha_traza.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from sha_traza import padding,schedule,trace
from hashlib import sha256
b=padding(b'abc')
assert len(b)==64 and b[:4]==bytes.fromhex('61626380')
assert schedule(b'abc')[15]==24
d,r=trace(b'abc')
assert r[0][0]==0x5d6aebcd
assert d==sha256(b'abc').digest()
print(d.hex())
try: padding(bytes(56))
except ValueError: print('segundo bloque fuera del modelo')
else: raise AssertionError('limite')
```

## Paso 3: interpretación y extensión

**Resultado esperado:** Digest ba7816bf…15ad; límite de 56 rechazado. Identifica W0, W15 y a después de t=0.

¿Por qué actualizar muchos trozos de bytes en hashlib produce mismo resultado? Señala dónde entra el estado de encadenamiento.

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
