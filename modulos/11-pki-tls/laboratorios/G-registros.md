# Laboratorio G — Framing TLS en memoria

[Índice](../README.md) · [Teoría](../09-tls-registros.md) · [Código fuente](../codigo/tls_records.py)

**Objetivo:** Interpretar cabeceras y distinguir contenido exterior.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/tls_records.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from tls_records import records,demo
r=records(bytes.fromhex('160303000101'))[0]
assert (r.content_type,r.legacy_version,r.length)==(22,'0303',1)
c,s,a,ok=demo()
assert c[0].content_type==s[0].content_type==22
assert all(r.content_type==23 for r in a) and ok
print([r.content_type for r in c],[r.content_type for r in s])
```

**Resultado esperado y verificado:** Handshake exterior 22 inicial, contenido protegido 23. Cantidades variables.

## Paso 3 — Contraste y evidencia

Corta un byte del registro sintético: debe rechazarse. No interpretas payload cifrado.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
