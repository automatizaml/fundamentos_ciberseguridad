# Laboratorio 10-C — HMAC y replay

[Índice](../README.md) · [Teoría](../05-hmac.md) · [Programa](../codigo/mac.py)

**Objetivo medible:** verificar vector y autenticar bytes de evento sin servidor.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. El reloj es simulado. No crear webhook externo, no imprimir claves. El idempotency store local no es transaccional. Prueba otro tenant, timestamp futuro y tag truncado.

## Paso 1: programa y predicción

```bash
python3 -B codigo/mac.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
import hmac
from mac import formula,frame,Event,tag,Receiver
from dataclasses import replace
assert formula(b''*20,b'Hi There')==hmac.digest(b''*20,b'Hi There','sha256')
assert frame(b'ab',b'c')!=frame(b'a',b'bc')
key=bytes(range(32)) # material publico de prueba; nunca real
e=Event(b'A',b'evt',1000,b'payload sintetico')
t=tag(key,e);r=Receiver(key,b'A')
assert not r.accept(replace(e,payload=b'cambio'),t,1000)
assert r.accept(e,t,1000)
assert not r.accept(e,t,1000)
assert not Receiver(key,b'A').accept(e,t,1061)
print('alteracion, repeticion y expiracion rechazadas')
```

## Paso 3: interpretación y extensión

**Resultado esperado:** Primera válida, repetida no; integridad y frescura distintas.

Propón índice único tenant+evento y política de reintento idempotente; qué pasa si proceso crashea entre insertar id y registrar efecto.

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
