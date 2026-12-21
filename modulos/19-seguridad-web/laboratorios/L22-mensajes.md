# Laboratorio 22 — postMessage, iframes y comunicación entre ventanas

[Índice](../README.md) · [Teoría](../22-mensajes.md) · [Código](../codigo/mensajes.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/mensajes.py
```

Salida observada:
```text
{'ok': {'tipo': 'visor-listo', 'id': 1}, 'otro_origen': None, 'otra_ventana': None}
```

Objeto de Python simula fuente; no evento de browser.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import mensajes as m; f=object(); p={'"'"'tipo'"'"':'"'"'visor-listo'"'"','"'"'id'"'"':1}; assert m.recibir(m.ORIGEN,f,f,p)==p; assert m.recibir(m.ORIGEN,object(),f,p) is None; assert m.recibir(m.ORIGEN,None,None,p) is None; print('"'"'origen, fuente y contrato'"'"')'
```

Salida observada: `origen, fuente y contrato`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Mensajes -q
```

Resultado observado: 6 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Define handshake y timeout de un visor aislado que no modifica documentos.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
