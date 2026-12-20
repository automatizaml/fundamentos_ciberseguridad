# Laboratorio D — Validación de rutas y propósito

[Índice](../README.md) · [Teoría](../05-validacion-rutas.md) · [Código fuente](../codigo/cadena.py)

**Objetivo:** Validar ruta completa con Store local, no solo firmas.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/cadena.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from pki import build,issue
from cadena import check
l=build(); i=[l.intermediate.cert]; r=[l.root.cert]
assert check(l.server.cert,i,r,l.now)==3
assert check(l.server.cert,[],r,l.now)==0
assert check(l.server.cert,i,[build().root.cert],l.now)==0
assert check(l.server.cert,i,r,l.now,'otro.test')==0
old=issue('Viejo',l.intermediate,l.now,dns='portal.test',before=-9,after=-2)
assert check(old.cert,i,r,l.now)==0
print('ruta válida y cuatro rechazos')
```

**Resultado esperado y verificado:** Longitud 3; raíz, intermedia, SAN, fecha incorrectos devuelven cero.

## Paso 3 — Contraste y evidencia

Haz hipótesis para una extensión crítica no soportada; ejecuta filtro Chain de unittest y explica resultado.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
