# 08-G — Dos tramos HTTP reales en loopback

[Índice](../README.md) · [Teoría](../07-proxies.md) · [Código](../codigo/proxy_local.py)

**Tiempo:** 60–90 min. Único laboratorio de red activa: 127.0.0.1, dos HTTPServer propios de vida acotada, puertos efímeros, sin DNS/TLS, una solicitud por ejecución. Ejecutar solo VM/host de desarrollo propio autorizado sin proxy concurrente ajeno. No cambiar binding a 0.0.0.0 ni puerto del backend dinámico por input.

```bash
python3 -B codigo/proxy_local.py
```

Resultados:
```text
(200, b'backend-sintetico')
(404, b'fuera-de-contrato')
```

Revisa LocalServer.get_request (timeout), Backend.do_GET (contrato), crear_gateway (destino 127.0.0.1 fijo), gateway (cabecera generada a partir del socket; no replica header original), ejecutar (puertos 0 asignados por SO, threads acotados y cierre). El cliente envía Host manual y cabecera falsa de ejemplo; no resuelve dominio ni contacta otras máquinas. Haz una prueba adicional:
```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from proxy_local import ejecutar
assert ejecutar(host="otro.invalid")[0]==404
assert ejecutar()[0]==200
PY
```
Explica por qué resultado verifica el contrato mínimo en backend, no que una app autenticó al usuario. El backend no recibe peticiones en casos 404 y termina por timeout; el código no expone un proxy general. Si el sandbox impide sockets, anota error, completa práctica 08-F offline. No ampliar binding ni usar captura viva. Evidencia salidas/diagrama; recuperación automática por cierre, ante error cerrar programa.
