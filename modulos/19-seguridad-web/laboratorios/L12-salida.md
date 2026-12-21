# Laboratorio 12 — Clientes HTTP de egreso: redirecciones, credenciales, presupuesto y respuesta

[Índice](../README.md) · [Teoría](../12-salida.md) · [Código](../codigo/salida.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/salida.py
```

Salida observada:
```text
{'ok': True, 'redirect': False, 'grande': False}
```

Presupuesto de modelo, no cliente ni medición.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import salida as m; assert m.aceptar(200,'"'"'application/json'"'"',4096,1500,0); assert not m.aceptar(200,'"'"'application/json'"'"',4097,1500,0); assert not m.aceptar(302,'"'"'application/json'"'"',12,50,1); print('"'"'límites y redirección denegada'"'"')'
```

Salida observada: `límites y redirección denegada`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Salida -q
```

Resultado observado: 6 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Razona diferencia de tamaño comprimido y decodificado; fija política de cierre y error.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
