# Laboratorio 10-K — Verificación Argon2id y migración

[Índice](../README.md) · [Teoría](../12-password-kdf.md) · [Programa](../codigo/passwords.py)

**Objetivo medible:** verificar perfiles, rechazo y actualización al login; estimar recursos sin pruebas de carga.

## Alcance y preparación

Ejecutar desde la raíz del módulo, en Python 3.12 y entorno local aislado con biblioteca cryptography 50.0.0 disponible. Datos exclusivamente sintéticos, sin red ni uso de sistemas reales. Solo contraseña ficticia de bytes. No registrar digest/sal reales ni ejecutar generación masiva. Un ejemplo secuencial puede medir duración local con perf_counter, no benchmark de seguridad. Rechazar parámetro enorme antes de crear KDF.

## Paso 1: programa y predicción

```bash
python3 -B codigo/passwords.py
```

Lee primero el código. Localiza entradas, invariantes, salida y situaciones de error; predice resultado de los cálculos antes de consultar salida. El programa no accede a archivos del host ni a servicios externos. Si falla importación, comprueba entorno y dependencia, no deshabilites validaciones.

## Paso 2: comprobación reproducible

Desde la carpeta del módulo, ejecuta el bloque en una sesión Python con `codigo` en PYTHONPATH (o guarda temporalmente fuera de producción y ejecuta con dicho PYTHONPATH).

```python
from passwords import register,verify,upgrade,pbkdf_demo,scrypt_demo
from dataclasses import replace
p=b'frase ficticia';r=register(p)
assert verify(p,r) and not verify(b'otra',r)
assert upgrade(b'otra',r) is None
n=upgrade(p,r)
assert n.memory_kib==65536 and verify(p,n)
try: verify(p,replace(r,memory_kib=10**12))
except ValueError: print('perfil rechazado')
else: raise AssertionError('perfil')
assert pbkdf_demo()==scrypt_demo()==32
print('migración verificada')
```

## Paso 3: interpretación y extensión

**Resultado esperado:** Perfil viejo 19456 KiB t2; nuevo 65536 KiB t3; candidato erróneo sin migración.

Calcula memoria de 8 verificaciones concurrentes a 64 MiB; distingue estimación de evidencia. Diseña actualización transaccional.

## Evidencia y recuperación

Registra comando, versión, resultado de asserts, una modificación controlada con datos de aula, interpretación del rechazo y limitación del modelo. Si falla, vuelve al vector original, verifica parámetros y añade un caso mínimo a tu copia de tests. No mostrar claves, verificadores de contraseña, secretos de intercambio o datos de otra persona; los valores hex específicamente publicados en los vectores son públicos. Cierra el intérprete al terminar; todos los cambios del programa son efímeros en memoria. Una suite exitosa no certifica seguridad.

**Criterio de logro:** ejecución correcta, explicación del mecanismo y al menos un caso de límite/fallo correctamente previsto.
