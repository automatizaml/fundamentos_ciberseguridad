# Laboratorio J — Handshake TLS real en MemoryBIO

[Índice](../README.md) · [Teoría](../12-tls12-reanudacion.md) · [Código fuente](../codigo/tls_bio.py)

**Objetivo:** Comparar TLS 1.3/1.2 con verificación obligatoria.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/tls_bio.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
import ssl
from tls_bio import demo,connect,contexts
from pki import build,files
assert demo()[::3]==('TLSv1.3',True)
assert demo(ssl.TLSVersion.TLSv1_2)[::3]==('TLSv1.2',True)
with files(build()) as p:
    try: connect(*contexts(p),hostname='otro.test')
    except ssl.SSLCertVerificationError: print('hostname rechazado')
    else: raise AssertionError()
```

**Resultado esperado y verificado:** Ambas versiones configuradas explícitamente completan en memoria; nombre inválido falla.

## Paso 3 — Contraste y evidencia

Filtra TLS en unittest: prueba versión incompatible y cadena omitida. No habilites versiones antiguas.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
