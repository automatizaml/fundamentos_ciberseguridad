# Laboratorio H — ClientHello propio

[Índice](../README.md) · [Teoría](../10-handshake-tls13.md) · [Código fuente](../codigo/clienthello.py)

**Objetivo:** Leer versión ofrecida, suites, SNI y ALPN sin capturar red.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/clienthello.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from clienthello import preview
h=preview()
assert h['legacy_version']=='0303' and '0304' in h['versions']
assert h['sni']==('portal.test',)
assert 'h2' in h['alpn'] and 'http/1.1' in h['alpn']
print(h)
```

**Resultado esperado y verificado:** legacy 0303, supported_versions 0304, SNI portal.test y ALPN h2/http1.1; grupos y suites varían.

## Paso 3 — Contraste y evidencia

Explica por qué legacy no indica versión negociada; distingue suite, grupo y firma.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
