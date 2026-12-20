# Laboratorio L — SNI y ALPN

[Índice](../README.md) · [Teoría](../14-sni-alpn.md) · [Código fuente](../codigo/sni_alpn.py)

**Objetivo:** Comprobar nombre solicitado y protocolo seleccionado.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/sni_alpn.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from sni_alpn import run
assert run()==('portal.test','http/1.1','http/1.1')
assert run(('http/1.1','h2'))[1:]==('h2','h2')
assert run(('curso-test',))[1:]==(None,None)
print('tres ofertas')
```

**Resultado esperado y verificado:** HTTP/1.1, h2, None; no se transmiten frames h2.

## Paso 3 — Contraste y evidencia

Explica qué pasaría con un proxy HTTP que enviara bytes HTTP/1.1 cuando seleccionó h2.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
