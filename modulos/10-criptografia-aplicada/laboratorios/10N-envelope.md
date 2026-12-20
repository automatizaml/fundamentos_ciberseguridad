# Laboratorio 10-N — Sobre por objeto y rotación KEK

[Índice](../README.md) · [Teoría](../15-envelope.md) · [Programa](../codigo/envelope.py)

**Objetivo medible:** envoltura por objeto, rewrap, aislamiento lógico de AAD y retirada segura simulada.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. Vault es modelo en memoria, no gestor de claves. Solo dos versiones, no cambios de base/KMS real. remaining es contador externo de confianza simulado.

## Paso 1: programa y predicción

```bash
python3 -B codigo/envelope.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from envelope import Vault
from cryptography.exceptions import InvalidTag
v=Vault();e=v.seal(b'A',b'D',b'demo')
assert len(e.wrapped)==40
v.rotate();n=v.rewrap(e,b'A',b'D')
assert n.kid=='v2' and n.ciphertext==e.ciphertext and n.nonce==e.nonce
assert v.open(n,b'A',b'D')==b'demo'
try: v.open(n,b'B',b'D')
except InvalidTag: print('tenant rechazado')
else: raise AssertionError('tenant')
try: v.retire('v1',1)
except ValueError: print('retirada rechazada')
else: raise AssertionError('retirada')
v.retire('v1',0) # solo inventario ficticio completamente migrado
assert v.open(n,b'A',b'D')==b'demo'
```

## Paso 3: interpretación y extensión

**Resultado esperado:** Cuerpo y nonce intactos; versión v2; rechazo contexto/retirada prematura.

Redacta requisitos de inventario de copias antes de una retirada real, diferencia rewrap frente recifrado por DEK comprometida.

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
