# Laboratorio C — CSR y política de emisión

[Índice](../README.md) · [Teoría](../04-csr-emision.md) · [Código fuente](../codigo/csr.py)

**Objetivo:** Comprobar prueba de posesión y límites del perfil de emisión.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/csr.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from pki import build,key
from csr import request,approve
l,k=build(),key()
r=request(k)
assert r.is_signature_valid
c=approve(r,l)
assert c.public_key().public_numbers()==k.public_key().public_numbers()
for bad in (request(k,dns='otra.test'),request(k,ca_request=True)):
    try: approve(bad,l)
    except ValueError: print('rechazo de política')
    else: raise AssertionError()
```

**Resultado esperado y verificado:** Solicitud válida emite hoja; dos solicitudes firmadas pero no autorizadas se rechazan.

## Paso 3 — Contraste y evidencia

Explica por qué una CA no debe copiar BasicConstraints solicitada. Distingue firma CSR y permiso de nombre.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
