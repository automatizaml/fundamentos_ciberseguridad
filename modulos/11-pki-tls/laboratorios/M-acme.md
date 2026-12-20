# Laboratorio M — Máquina de estados ACME

[Índice](../README.md) · [Teoría](../08-acme.md) · [Código fuente](../codigo/acme_model.py)

**Objetivo:** Modelar orden, autorizaciones y finalize separados.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/acme_model.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from acme_model import Order,Status,dns_value
o=Order(['portal.test','api.test'])
o.authorization('portal.test',True); assert o.status==Status.PENDING
o.authorization('api.test',True); assert o.status==Status.READY
o.finalize(['api.test','portal.test']); assert o.status==Status.PROCESSING
o.complete(True); assert o.status==Status.VALID
assert len(dns_value(b'token-publico.thumbprint-publica'))==43
print('orden sintética válida')
```

**Resultado esperado y verificado:** pending → ready → processing → valid en modelo, hash base64url de 43 caracteres.

## Paso 3 — Contraste y evidencia

Cambia nombres de CSR y observa ValueError; ninguna solicitud DNS/CA ocurre.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
