# Laboratorio 04 — Navegación segura, redirecciones y validación de destinos

[Índice](../README.md) · [Teoría](../04-enlaces.md) · [Código](../codigo/enlaces.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/enlaces.py
```

Salida observada:
```text
{'inicio': '/portal', 'documentos': '/portal/documentos', 'ayuda': '/portal/ayuda'}
```

Mapeo cerrado; no parsing ni navegación real.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import enlaces as m; assert m.destino('"'"'documentos'"'"')=='"'"'/portal/documentos'"'"'; exec("try:\n m.destino('"'"'otro'"'"')\nexcept ValueError: print('"'"'destino no permitido'"'"')\nelse: raise AssertionError('"'"'denegación'"'"')")'
```

Salida observada: `destino no permitido`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Enlaces -q
```

Resultado observado: 4 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Añade en diseño una opción interna auditoría con autorización por rol; no aceptar URL libre.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
