# Laboratorio 09 — Métodos HTTP, Origin, Fetch Metadata y control de petición mutadora

[Índice](../README.md) · [Teoría](../09-peticion.md) · [Código](../codigo/peticion.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/peticion.py
```

Salida observada:
```text
{'permitida': True, 'otro_origen': False, 'sin_token': False, 'get': False}
```

Contrato conservador de servidor; headers sintéticos, no navegador.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import peticion as m; assert m.autorizar('"'"'POST'"'"',m.ORIGEN,'"'"'same-origin'"'"','"'"'application/json'"'"',True); assert not m.autorizar('"'"'GET'"'"',m.ORIGEN,'"'"'same-origin'"'"','"'"'application/json'"'"',True); assert not m.autorizar('"'"'POST'"'"',m.ORIGEN,'"'"'cross-site'"'"','"'"'application/json'"'"',True); print('"'"'método y contexto'"'"')'
```

Salida observada: `método y contexto`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Peticion -q
```

Resultado observado: 8 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Define tratamiento de Fetch Metadata ausente y por qué Origin no autentica.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
