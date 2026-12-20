# Laboratorio 10-J — HKDF y dominios

[Índice](../README.md) · [Teoría](../11-hkdf.md) · [Programa](../codigo/kdf.py)

**Objetivo medible:** reproducir Extract/Expand y distinguir contextos de clave.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. Entradas de RFC públicas y fijas; no usar claves resultantes. El programa de aula ilustra fórmula, y biblioteca verifica. No usar HKDF para contraseña.

## Paso 1: programa y predicción

```bash
python3 -B codigo/kdf.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from kdf import extract,expand,derive,labels
ikm=b''*22;s=bytes(range(13));info=bytes(range(0xf0,0xfa))
prk=extract(s,ikm);out=expand(prk,info,42)
assert prk.hex().startswith('077709362c2e32df')
assert out==derive(ikm,s,info,42)
a,b=labels(ikm,s,b'A')
assert a!=b and labels(ikm,s,b'A')!=labels(ikm,s,b'B')
try: expand(prk,info,8161)
except ValueError: print('limite rechazado')
else: raise AssertionError('limite')
```

## Paso 3: interpretación y extensión

**Resultado esperado:** Vector de 42 bytes correcto, contextos diferentes, tope 8160.

Define etiquetas de dirección cliente→servidor y servidor→cliente. ¿Por qué no basta concatenar texto sin encuadre?

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
