# Laboratorio 13 — Seguridad de cargas: multipart, tamaño, tipo y validación por parser

[Índice](../README.md) · [Teoría](../13-carga.md) · [Código](../codigo/carga.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/carga.py
```

Salida observada:
```text
{'bytes': 17, 'sha256': '8b5b58638e75beface88a9e87d7ae6e41d837f88908e605bfed148f8c998f56b', 'tipo': 'text/plain', 'estado': 'CUARENTENA'}
```

Lectura real acotada de BytesIO, digest real, no multipart/AV.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import carga as m; import io; r=m.recibir(io.BytesIO(b'"'"'x'"'"'*4096),'"'"'text/plain'"'"'); assert r['"'"'bytes'"'"']==4096 and r['"'"'estado'"'"']=='"'"'CUARENTENA'"'"'; exec("try:\n m.recibir(io.BytesIO(b'"'"'x'"'"'*4097),'"'"'text/plain'"'"')\nexcept ValueError: print('"'"'límite exacto'"'"')\nelse: raise AssertionError('"'"'denegación'"'"')")'
```

Salida observada: `límite exacto`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Carga -q
```

Resultado observado: 9 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Prueba texto UTF-8 inocuo y digest; distingue MIME declarado de validación.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
