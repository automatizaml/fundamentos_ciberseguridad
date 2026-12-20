# Laboratorio P — OpenSSL: inspección y verificación

[Índice](../README.md) · [Teoría](../15-operacion-diagnostico.md) · [Código fuente](../codigo/openssl_lab.py)

**Objetivo:** Contrastar salida exitosa de inspección y validación real.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/openssl_lab.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from openssl_lab import run
for case,success in [('verify',True),('missing-intermediate',False),('wrong-name',False),('crl-revoked',False),('crl-clear',True),('x509-dates',True),('csr',True)]:
    assert run(case)==(True,success)
    print(case,success)
```

**Resultado esperado y verificado:** Éxitos y rechazos esperados, incluso código de retorno no cero del proceso hijo.

## Paso 3 — Contraste y evidencia

Consulta catálogo D con los 22 casos fijos. -CAfile y -untrusted son roles diferentes.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
