# Laboratorio 06 — Content Security Policy: directivas, nonce, hashes y rollout

[Índice](../README.md) · [Teoría](../06-csp.md) · [Código](../codigo/csp.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/csp.py
```

Salida observada:
```text
{'estatica': "default-src 'none'; base-uri 'none'; object-src 'none'; frame-ancestors 'none'; form-action 'self'; style-src 'self'; img-src 'self'", 'nonce_longitud': 32, 'vinculado': True, 'repetido': False, 'otra_politica': False}
```

Construcción de política y azar real; no enforcement browser.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import csp as m; n,p=m.dinamica(); n2,p2=m.dinamica(); assert n!=n2 and m.verificar(n,p) and not m.verificar(n,p2); print('"'"'nonce distinto y vínculo exacto; no se imprime'"'"')'
```

Salida observada: `nonce distinto y vínculo exacto; no se imprime`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k CSP -q
```

Resultado observado: 6 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Identifica default-src, base-uri, frame-ancestors, form-action; define qué recursos necesita un visor.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
