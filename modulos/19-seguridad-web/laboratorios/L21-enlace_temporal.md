# Laboratorio 21 — Capacidades, enlaces temporales, expiración y consumo único

[Índice](../README.md) · [Teoría](../21-enlace_temporal.md) · [Código](../codigo/enlace_temporal.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/enlace_temporal.py
```

Salida observada:
```text
{'otro': False, 'propio': True, 'repetido': False}
```

HMAC real efímero, no URL ni atomicidad multiworker.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import enlace_temporal as m; v=m.Capacidades(); p,f=v.emitir('"'"'ana'"'"','"'"'A'"'"',1,100); assert not v.consumir(p,f,'"'"'bea'"'"',101); assert v.consumir(p,f,'"'"'ana'"'"',101); assert not v.consumir(p,f,'"'"'ana'"'"',102); print('"'"'consumo único secuencial; no token mostrado'"'"')'
```

Salida observada: `consumo único secuencial; no token mostrado`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Temporal -q
```

Resultado observado: 9 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Razona revocación, expiración y concurrencia; no uses patrón como protocolo de autenticación.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
