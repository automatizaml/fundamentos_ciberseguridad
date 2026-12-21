# Laboratorio K — Contrato HTTP y cabeceras defensivas verificadas localmente

[Volver al módulo](../README.md) · [Teoría](../11-http.md) · [Código](../codigo/http_local.py)

## Objetivo, alcance y arquitectura

Examinar respuestas HTTP REALES de un servidor propio de vida acotada y rutas fijas. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

Servidor liga solo 127.0.0.1:0; cliente HTTPConnection propio consume tres rutas con timeout y cierre. Usar entorno aislado. No modificar endpoints/puerto/bind ni enviar otros clientes.

## Demostración verificada

```bash
python3 -B codigo/http_local.py
```

Salida obtenida (en U se resumen campos de salida):

```text
[
  {
    "ruta": "/salud",
    "status": 200,
    "datos": {
      "estado": "ok"
    },
    "tipo": "application/json",
    "cache": "no-store",
    "nosniff": "nosniff",
    "csp": "default-src 'none'; frame-ancestors 'none'; base-uri 'none'",
    "longitud_ok": true,
    "hsts": false
  },
  {
    "ruta": "/resumen",
    "status": 200,
    "datos": {
      "id": "D-1",
      "estado": "aprobado"
    },
    "tipo": "application/json",
    "cache": "no-store",
    "nosniff": "nosniff",
    "csp": "default-src 'none'; frame-ancestors 'none'; base-uri 'none'",
    "longitud_ok": true,
    "hsts": false
  },
  {
    "ruta": "/ausente",
    "status": 404,
    "datos": {
      "error": "no disponible"
    },
    "tipo": "application/json",
    "cache": "no-store",
    "nosniff": "nosniff",
    "csp": "default-src 'none'; frame-ancestors 'none'; base-uri 'none'",
    "longitud_ok": true,
    "hsts": false
  }
]
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from http_local import ejecutar
r=ejecutar()
assert [x["status"] for x in r]==[200,200,404]
assert r[1]["datos"]=={"id":"D-1","estado":"aprobado"}
assert r[2]["datos"]=={"error":"no disponible"}
assert all(x["longitud_ok"] and x["cache"]=="no-store" and x["nosniff"]=="nosniff" for x in r)
assert not any(x["hsts"] for x in r)
print("3 respuestas, DTO, cabeceras y longitud observados; sin HSTS/TLS")
PY
```

Resultado observado:

```text
3 respuestas, DTO, cabeceras y longitud observados; sin HSTS/TLS
```

Comprobar cabeceras no prueba su aplicación por un navegador. No se evalúa CORS real, autenticación o concurrencia. Si el entorno no permite loopback, reporta bloqueado, no cambies el bind.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k HTTP -v
```

Filtro equivalente en modo quiet: 10 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
