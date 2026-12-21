# Laboratorio 18 — Autorización por función y propiedad: mass assignment, DTO y schemas

[Índice](../README.md) · [Teoría](../18-propiedades.md) · [Código](../codigo/propiedades.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/propiedades.py
```

Salida observada:
```text
{'propio': {'id': 1, 'titulo': 'Nuevo título', 'estado': 'borrador'}, 'lector': None}
```

DTO/inmutabilidad de fixture, no DB; API ASGI tiene efecto local separado.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import propiedades as m; assert m.editar('"'"'ana'"'"','"'"'A'"'"',1,{'"'"'titulo'"'"':'"'"'Nuevo'"'"'})['"'"'titulo'"'"']=='"'"'Nuevo'"'"'; exec("try:\n m.editar('"'"'ana'"'"','"'"'A'"'"',1,{'"'"'titulo'"'"':'"'"'Nuevo'"'"','"'"'estado'"'"':'"'"'firmado'"'"'})\nexcept ValueError: print('"'"'propiedad extra denegada'"'"')\nelse: raise AssertionError('"'"'denegación'"'"')")'
```

Salida observada: `propiedad extra denegada`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Propiedades -q
```

Resultado observado: 5 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Diseña schema de firma sin permitir actor, tenant y estado enviado libremente.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
