# Laboratorio 27 — Laboratorio FastAPI real en memoria: contratos HTTP y pruebas negativas

[Índice](../README.md) · [Teoría](../27-api_aula.md) · [Código](../codigo/api_aula.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/api_aula.py
```

Salida observada:
```text
{'estados': [200, 404, 403, 403, 422, 422, 413, 200, 200, 200, 200, 200, 200, 400], 'antes': {'id': 1, 'titulo': 'Contrato A', 'estado': 'borrador'}, 'intacto': True, 'despues': {'id': 1, 'titulo': 'Informe <Q1> & cierre', 'estado': 'borrador'}, 'B': {'id': 1, 'titulo': 'Contrato B', 'estado': 'borrador'}, 'dto': ['estado', 'id', 'titulo'], 'headers': True, 'descarga_attachment': True, 'cors': True, 'cors_ajeno': True}
```

Framework real y ASGITransport de memoria, no socket/browser, identidad de aula no auth.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import api_aula as m; r=m.ejemplo(); assert r['"'"'estados'"'"']==[200,404,403,403,422,422,413,200,200,200,200,200,200,400]; assert r['"'"'intacto'"'"'] and r['"'"'B'"'"']['"'"'titulo'"'"']=='"'"'Contrato B'"'"' and r['"'"'despues'"'"']['"'"'titulo'"'"']=='"'"'Informe <Q1> & cierre'"'"'; assert r['"'"'cors'"'"'] and r['"'"'cors_ajeno'"'"']; print('"'"'14 solicitudes ASGI y efecto verificado'"'"')'
```

Salida observada: `14 solicitudes ASGI y efecto verificado`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k ASGI -q
```

Resultado observado: 10 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_asgi.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Identifica cuándo el cambio ocurre y por qué un preflight no concede acceso. No levantar el fixture.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
