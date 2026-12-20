# Laboratorio N — Inventario y coincidencia de clave

[Índice](../README.md) · [Teoría](../15-operacion-diagnostico.md) · [Código fuente](../codigo/inventario.py)

**Objetivo:** Distinguir expiración prevista, alerta y clave correspondiente.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/inventario.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from datetime import timedelta
from pki import build
from inventario import same_key,classify,inventory
l=build(); c=l.server.cert
assert same_key(c,l.server.private)
assert not same_key(c,l.client.private)
assert classify(c,l.now)=='renovar'
assert classify(c,l.now+timedelta(days=8))=='vencido'
assert len(inventory(c,l.now)['fingerprint_sha256'])==64
print('inventario controlado')
```

**Resultado esperado y verificado:** Coincide el par correcto, alerta 14 días, vencido al día 8.

## Paso 3 — Contraste y evidencia

Prueba umbral 1 día. No publiques huellas reales si son información interna.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
