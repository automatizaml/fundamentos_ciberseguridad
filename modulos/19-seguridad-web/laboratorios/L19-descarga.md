# Laboratorio 19 — Descargas seguras, Content-Disposition, vistas previas y aislamiento

[Índice](../README.md) · [Teoría](../19-descarga.md) · [Código](../codigo/descarga.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/descarga.py
```

Salida observada:
```text
{'status': 200, 'cabeceras': {'Content-Type': 'application/octet-stream', 'Content-Disposition': 'attachment; filename="documento-1.bin"', 'X-Content-Type-Options': 'nosniff', 'Cache-Control': 'private, no-store'}, 'bytes': 28, 'ajeno': 404}
```

Contrato de bytes y headers; no archivo real servido ni navegador.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import descarga as m; s,h,b=m.entregar('"'"'ana'"'"','"'"'A'"'"',1); assert s==200 and h['"'"'Content-Disposition'"'"']=='"'"'attachment; filename="documento-1.bin"'"'"' and bool(b); assert m.entregar('"'"'ana'"'"','"'"'B'"'"',1)==(404,{'"'"'Cache-Control'"'"':'"'"'no-store'"'"'},b'"'"''"'"'); print('"'"'attachment y denegación'"'"')'
```

Salida observada: `attachment y denegación`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Descarga -q
```

Resultado observado: 6 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Define vista previa como derivado en origen separado y pruebas de autorización.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
