# Laboratorio 01 — Modelo de seguridad del navegador: origen, sitio y fronteras

[Índice](../README.md) · [Teoría](../01-origen.md) · [Código](../codigo/origen.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/origen.py
```

Salida observada:
```text
{'igual': True, 'otro_host': False, 'otro_puerto': False}
```

El catálogo sólo reconoce tres orígenes fijos. No reproduce Public Suffix List ni reglas completas de navegador.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import origen as m; assert m.mismo('"'"'https://portal.lab.test'"'"','"'"'https://portal.lab.test'"'"'); assert not m.mismo('"'"'https://portal.lab.test'"'"','"'"'https://api.lab.test'"'"'); assert not m.mismo('"'"'https://portal.lab.test'"'"','"'"'https://portal.lab.test:8443'"'"'); print('"'"'esquema, host y puerto'"'"')'
```

Salida observada: `esquema, host y puerto`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Origen -q
```

Resultado observado: 5 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Dibuja mismo origen y mismo sitio; explica por qué las rutas no son otra frontera.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
