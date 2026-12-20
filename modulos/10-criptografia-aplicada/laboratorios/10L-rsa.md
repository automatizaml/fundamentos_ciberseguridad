# Laboratorio 10-L — Cifrado híbrido RSA-OAEP + AES-GCM

[Índice](../README.md) · [Teoría](../13-rsa-oaep.md) · [Programa](../codigo/hibrido_rsa.py)

**Objetivo medible:** envolver una DEK temporal y verificar contexto; calcular capacidad OAEP.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. Pares nuevos locales generados por biblioteca, no guardar/exportar privadas, no usar clave real. Documento ficticio ≤64 KiB. No probar contra servicio ajeno.

## Paso 1: programa y predicción

```bash
python3 -B codigo/hibrido_rsa.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from hibrido_rsa import make_key,capacity,seal,unseal
from cryptography.exceptions import InvalidTag
k=make_key()
assert capacity(k.key_size)==190
r=seal(k.public_key(),b'A',b'demo')
assert len(r.wrapped)==256 and unseal(k,b'A',r)==b'demo'
try: unseal(k,b'B',r)
except InvalidTag: print('AAD cruzado rechazado')
else: raise AssertionError('tenant')
try: unseal(make_key(),b'A',r)
except ValueError: print('privada incorrecta rechazada')
else: raise AssertionError('privada')
```

## Paso 3: interpretación y extensión

**Resultado esperado:** DEK envuelta 256 bytes, capacidad 190; no autentica al emisor.

Compara RSA 2048 con 3072 y SHA-512; explica por qué envoltura no es firma ni forward secrecy.

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
