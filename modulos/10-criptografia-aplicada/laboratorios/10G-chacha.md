# Laboratorio 10-G — Quarter-round ChaCha20 y Poly1305

[Índice](../README.md) · [Teoría](../09-chacha-poly.md) · [Programa](../codigo/chacha_traza.py)

**Objetivo medible:** explicar rotación, módulo 2^32 y polinomio módulo primo.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. Solo vector de RFC 8439. Quarter-round no genera flujo completo; Poly1305 ejecuta un caso público concreto. No adaptar a MAC con clave reutilizada.

## Paso 1: programa y predicción

```bash
python3 -B codigo/chacha_traza.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from chacha_traza import quarter,poly_demo
a=quarter(0x11111111,0x01020304,0x9b8d6f43,0x01234567)
assert a==(0xea2a92f4,0xcb1cf8ce,0x4581472e,0x5881c4bb)
assert poly_demo()=='a8061dc1305136c6c22b8baf0c0127a9'
print('vectores correctos')
```

## Paso 3: interpretación y extensión

**Resultado esperado:** Ambos vectores correctos; Poly1305 usa p=2^130−5.

Compara campo binario GHASH y módulo primo Poly1305, orden de bytes de longitudes y razón de no repetir nonce.

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
