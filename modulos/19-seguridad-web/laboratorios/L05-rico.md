# Laboratorio 05 — HTML enriquecido, Markdown, sanitización y contenido RAG

[Índice](../README.md) · [Teoría](../05-rico.md) · [Código](../codigo/rico.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/rico.py
```

Salida observada:
```text
<strong>Contrato A &amp; B</strong><p>&lt;anexo&gt;</p>
```

Render tipado, no sanitizador HTML general.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import rico as m; assert m.render([{'"'"'tipo'"'"':'"'"'enfasis'"'"','"'"'texto'"'"':'"'"'A & B'"'"'}])=='"'"'<em>A &amp; B</em>'"'"'; exec("try:\n m.render([{'"'"'tipo'"'"':'"'"'otro'"'"','"'"'texto'"'"':'"'"'aula'"'"'}])\nexcept ValueError: print('"'"'bloque no permitido'"'"')\nelse: raise AssertionError('"'"'denegación'"'"')")'
```

Salida observada: `bloque no permitido`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Rico -q
```

Resultado observado: 5 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Diseña un bloque de cita; fija campos, límites y tratamiento del texto.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
