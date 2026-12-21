# Laboratorio 15 — Contenedores ZIP, presupuestos de descompresión y extracción segura

[Índice](../README.md) · [Teoría](../15-archivo_zip.md) · [Código](../codigo/archivo_zip.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/archivo_zip.py
```

Salida observada:
```text
{'miembros': ['documento.txt', 'indice.txt'], 'bytes': 231, 'determinista': True, 'invalido': None}
```

ZIP real almacenado sin compresión ni extracción, sólo nombres cerrados.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import archivo_zip as m; b=m.construir({'"'"'documento.txt'"'"':b'"'"'aula'"'"','"'"'indice.txt'"'"':b'"'"'1'"'"'}); assert sorted(m.inspeccionar(b))==['"'"'documento.txt'"'"','"'"'indice.txt'"'"']; assert m.inspeccionar(b[:-10]) is None; print('"'"'miembros y truncado'"'"')'
```

Salida observada: `miembros y truncado`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k ZIP -q
```

Resultado observado: 7 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Predice diferencia entre miembro permitido y nombre ordinario no previsto; no construir rutas ni archivos externos.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
