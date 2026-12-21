# Laboratorio 25 — Seguridad de agentes RAG: datos no confiables, herramientas, permisos

[Índice](../README.md) · [Teoría](../25-rag.md) · [Código](../codigo/rag.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/rag.py
```

Salida observada:
```text
{'propio': {'id': 1, 'titulo': 'Contrato A', 'estado': 'borrador'}, 'ajeno': None, 'otra_accion': None}
```

No LLM ni herramientas externas, sólo decisión de política local.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import rag as m; assert m.herramienta('"'"'ana'"'"','"'"'A'"'"',{'"'"'accion'"'"':'"'"'resumen'"'"','"'"'id'"'"':1})['"'"'titulo'"'"']=='"'"'Contrato A'"'"'; assert m.herramienta('"'"'ana'"'"','"'"'B'"'"',{'"'"'accion'"'"':'"'"'resumen'"'"','"'"'id'"'"':1}) is None; assert m.herramienta('"'"'ana'"'"','"'"'A'"'"',{'"'"'accion'"'"':'"'"'resumen'"'"','"'"'id'"'"':1,'"'"'tenant'"'"':'"'"'B'"'"'}) is None; print('"'"'contrato y ACL independiente del modelo'"'"')'
```

Salida observada: `contrato y ACL independiente del modelo`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k RAG -q
```

Resultado observado: 5 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Diseña herramienta de lectura versus escritura; confirmación humana e idempotencia.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
