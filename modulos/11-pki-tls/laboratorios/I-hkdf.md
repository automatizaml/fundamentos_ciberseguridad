# Laboratorio I — Vector público del key schedule

[Índice](../README.md) · [Teoría](../11-key-schedule.md) · [Código fuente](../codigo/tls_schedule.py)

**Objetivo:** Reconstruir valores RFC 8448 y etiqueta, sin secretos reales.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/tls_schedule.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from tls_schedule import trace,label,nonce
t=trace()
assert t['early']=='33ad0a1c607ec03b09e6cd9893680ce210adf300aa1f2660e1b22e10f170f92a'
assert t['c_hs']!=t['s_hs']
assert label(b'finished',b'',32).hex()=='00200e746c7331332066696e697368656400'
assert nonce(bytes(12),1)==bytes(11)+b'\x01'
print('vector y nonce verificados')
```

**Resultado esperado y verificado:** Los valores son públicos y reproducibles.

## Paso 3 — Contraste y evidencia

Compara nonce secuencia 0,1,2; explica por qué no puede reutilizarse clave/nonce.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
