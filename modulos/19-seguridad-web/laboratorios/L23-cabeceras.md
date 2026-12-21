# Laboratorio 23 — Clickjacking y cabeceras: enmarcado, referrer, aislamiento y políticas

[Índice](../README.md) · [Teoría](../23-cabeceras.md) · [Código](../codigo/cabeceras.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/cabeceras.py
```

Salida observada:
```text
{'base': [], 'sin_csp': ['Content-Security-Policy']}
```

Headers exactos de fixture, no efecto en navegador.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import cabeceras as m; assert not m.revisar(m.BASE); assert m.revisar({k:v for k,v in m.BASE.items() if k!='"'"'Content-Security-Policy'"'"'})==['"'"'Content-Security-Policy'"'"']; print('"'"'baseline declarativa'"'"')'
```

Salida observada: `baseline declarativa`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Cabeceras -q
```

Resultado observado: 4 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Separa frame-src/frame-ancestors y respuesta de descarga del portal.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
