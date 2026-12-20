# Laboratorio A — Jerarquía X.509

[Índice](../README.md) · [Teoría](../01-confianza.md) · [Código fuente](../codigo/pki.py)

**Objetivo:** Distinguir ancla, emisor, hoja y prueba de emisión.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/pki.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from pki import build,files
from cryptography import x509
l=build()
for pair in (l.root,l.intermediate,l.server,l.client):
    print(pair.cert.subject.rfc4514_string(),
          pair.cert.extensions.get_extension_for_class(x509.BasicConstraints).value)
l.server.cert.verify_directly_issued_by(l.intermediate.cert)
with files(l) as p:
    assert (p/'server-chain.pem').exists()
    assert not (p/'root.key').exists()
assert not p.exists()
```

**Resultado esperado y verificado:** Cuatro sujetos, CA true/true/false/false; pathLen 1/0. El directorio desaparece.

## Paso 3 — Contraste y evidencia

Compara una firma directa con una validación completa del laboratorio D; la primera no prueba anclaje o SAN.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
