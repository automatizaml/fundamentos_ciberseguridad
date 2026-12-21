# Laboratorio 11 — SSRF: autoridad de egreso, resolución y política de destino

[Índice](../README.md) · [Teoría](../11-egress.md) · [Código](../codigo/egress.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/egress.py
```

Salida observada:
```text
{'valido': {'host': 'catalogo.lab.test', 'puerto': 443, 'ruta': '/v1/estado', 'ips': ('192.0.2.10',), 'red': 'NO_CONECTAR_FIXTURE'}, 'otro': None, 'sin_respuesta': None}
```

Direcciones documentales; únicamente consistencia declarativa.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import egress as m; assert m.plan('"'"'catalogo'"'"',('"'"'192.0.2.10'"'"','"'"'2001:db8::10'"'"'))['"'"'red'"'"']=='"'"'NO_CONECTAR_FIXTURE'"'"'; assert m.plan('"'"'catalogo'"'"',('"'"'192.0.2.10'"'"','"'"'192.0.2.20'"'"')) is None; print('"'"'conjunto cerrado; sin DNS ni red'"'"')'
```

Salida observada: `conjunto cerrado; sin DNS ni red`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Egress -q
```

Resultado observado: 9 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Completa ficha de destino de integración sintética: identidad TLS, límites, método/backend, sin acceso a URL real.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
