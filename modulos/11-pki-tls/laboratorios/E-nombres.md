# Laboratorio E — SAN DNS/IP y comodines

[Índice](../README.md) · [Teoría](../06-identidad-nombres.md) · [Código fuente](../codigo/nombres.py)

**Objetivo:** Separar DNS-ID e IP-ID; comparar alcance de wildcard.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/nombres.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from nombres import dns_match,ip_match
for ref,pat,ok in [('Portal.TEST','portal.test',True),('a.portal.test','*.portal.test',True),('a.b.portal.test','*.portal.test',False),('portal.test','*.portal.test',False),('127.0.0.1','127.0.0.1',False)]:
    assert dns_match(ref,pat)==ok
assert ip_match('::1','0:0:0:0:0:0:0:1')
assert not ip_match('127.0.0.1','127.0.0.2')
print('siete comparaciones')
```

**Resultado esperado y verificado:** Solo los dos primeros DNS coinciden; IP equivalentes coinciden.

## Paso 3 — Contraste y evidencia

Compara con cadena: el modelo no reemplaza validación de servicio TLS, ni implementa IDNA.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
