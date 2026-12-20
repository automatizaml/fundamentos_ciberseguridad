# Laboratorio K — mTLS y decisión por tenant

[Índice](../README.md) · [Teoría](../13-mtls.md) · [Código fuente](../codigo/mtls.py)

**Objetivo:** Separar identidad criptográfica y autorización.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/mtls.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from mtls import run
assert run('A','read')
assert run('A','status')
assert not run('B','read')
assert not run('A','delete')
assert not run(client_identity='spiffe://curso.test/tenant/B/service/api')
print('dos permisos y tres denegaciones')
```

**Resultado esperado y verificado:** La ruta puede validar incluso si política de aplicación deniega.

## Paso 3 — Contraste y evidencia

Ejecuta Mutual/test_no_client: diferencia rechazo de handshake y denegación posterior.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
