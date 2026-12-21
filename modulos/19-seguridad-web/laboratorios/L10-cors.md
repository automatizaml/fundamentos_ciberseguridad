# Laboratorio 10 — CORS: preflight, credenciales, cache y límites de autorización

[Índice](../README.md) · [Teoría](../10-cors.md) · [Código](../codigo/cors.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/cors.py
```

Salida observada:
```text
{'permitido': True, 'otro': False, 'metodo': False, 'header': False}
```

Modelo no aplica política de navegador; ASGI separado verifica servidor.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import cors as m; h=m.preflight(m.ORIGEN,'"'"'POST'"'"',('"'"'Content-Type'"'"','"'"'X-CSRF-Token'"'"')); assert h['"'"'Access-Control-Allow-Origin'"'"']==m.ORIGEN and '"'"'Origin'"'"' in h['"'"'Vary'"'"']; assert not m.preflight('"'"'https://otro.lab.test'"'"','"'"'POST'"'"',()); print('"'"'origen exacto y vary'"'"')'
```

Salida observada: `origen exacto y vary`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k CORS -q
```

Resultado observado: 6 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Compara OPTIONS y POST, explica por qué preflight válido no autoriza recurso.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
