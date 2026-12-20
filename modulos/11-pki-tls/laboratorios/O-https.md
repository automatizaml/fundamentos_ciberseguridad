# Laboratorio O — HTTPS real por loopback

[Índice](../README.md) · [Teoría](../15-operacion-diagnostico.md) · [Código fuente](../codigo/https_local.py)

**Objetivo:** Consumir un endpoint efímero con tres clientes.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/https_local.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from https_local import run
for client in ('python','curl','openssl'):
    print(client,run(client))
    assert run(client)==(True,'TLSv1.3')
```

**Resultado esperado y verificado:** Python/curl verifican TLS y respuesta; OpenSSL confirma handshake. (True, TLSv1.3).

## Paso 3 — Contraste y evidencia

Consulta la implementación de --resolve; no modifica DNS ni almacén de confianza. Cada llamada abre un servidor propio y se cierra.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
