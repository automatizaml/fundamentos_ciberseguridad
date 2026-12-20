# Laboratorio B — DER y TLV

[Índice](../README.md) · [Teoría](../02-asn1-der.md) · [Código fuente](../codigo/der_tlv.py)

**Objetivo:** Separar representación y estructura, sin validar criptografía.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/der_tlv.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from der_tlv import read,certificate_shape
from pki import build,der
t=read(bytes.fromhex('02017f'))
assert (t.tag,t.header,t.start,t.end)==(2,2,2,3)
assert tuple(a for a,b in certificate_shape(der(build().server.cert)))==(48,48,3)
try: read(bytes.fromhex('048180'))
except ValueError: print('truncado rechazado')
else: raise AssertionError()
```

**Resultado esperado y verificado:** Tag 2, forma 48/48/3 y error controlado en truncamiento.

## Paso 3 — Contraste y evidencia

Cambia el campo de longitud del TLV sintético a 0x02 sin añadir un byte; debe fallar.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
