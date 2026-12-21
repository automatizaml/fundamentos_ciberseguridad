# Laboratorio 24 — Disponibilidad y abuso de recursos: tamaño, cuota, rate limit, tiempo

[Índice](../README.md) · [Teoría](../24-limites.md) · [Código](../codigo/limites.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/limites.py
```

Salida observada:
```text
{'borde': True, 'bytes': False, 'solicitudes': False}
```

Modelo, no tráfico ni medición de tiempos reales.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import limites as m; assert m.admitir(4096,3,1500,10); assert not m.admitir(4096,3,1501,10); assert not m.admitir(4096,4,1500,10); print('"'"'fronteras de presupuesto'"'"')'
```

Salida observada: `fronteras de presupuesto`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Limites -q
```

Resultado observado: 6 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Estima cuotas por tenant para preview/RAG, define qué ocurre con backlog.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
