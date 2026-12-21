# Laboratorio 26 — Auditoría de seguridad web, logs, evidencia y privacidad

[Índice](../README.md) · [Teoría](../26-auditoria.md) · [Código](../codigo/auditoria.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/auditoria.py
```

Salida observada:
```text
{"accion": "editar", "actor": "ana", "correlacion": 10, "resultado": "DENEGADO", "tenant": "A"}
```

Modelo no persistido ni log de producción.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import auditoria as m; import json; r=json.loads(m.evento('"'"'ana'"'"','"'"'cargar'"'"','"'"'DENEGADO'"'"',1)); assert set(r)=={'"'"'actor'"'"','"'"'tenant'"'"','"'"'accion'"'"','"'"'resultado'"'"','"'"'correlacion'"'"'}; print('"'"'evento mínimo sin token ni archivo'"'"')'
```

Salida observada: `evento mínimo sin token ni archivo`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Auditoria -q
```

Resultado observado: 4 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Propón timestamp, referencia segura, correlación y retención; no registrar cuerpos o cookies.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
