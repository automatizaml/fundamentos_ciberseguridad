# Laboratorio 02 — XSS: parser HTML, codificación contextual y límites de una prueba

[Índice](../README.md) · [Teoría](../02-html.md) · [Código](../codigo/html_seguro.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/html_seguro.py
```

Salida observada:
```text
{'html': '<p title="Informe &lt;Q1&gt; &amp; &quot;Marco&quot;">Informe &lt;Q1&gt; &amp; &quot;Marco&quot;</p>', 'tags': ['p'], 'texto': 'Informe <Q1> & "Marco"', 'atributos': [('title', 'Informe <Q1> & "Marco"')]}
```

HTMLParser interpreta representación, no ejecuta navegador; se comprueba estructura y texto exacto.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import html_seguro as m; s='"'"'Informe <Q1> & "Marco"'"'"'; r=m.observar(s); assert r['"'"'tags'"'"']==['"'"'p'"'"'] and r['"'"'texto'"'"']==s and r['"'"'atributos'"'"']==[('"'"'title'"'"',s)]; print('"'"'estructura y valor conservados'"'"')'
```

Salida observada: `estructura y valor conservados`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k HTML -q
```

Resultado observado: 6 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Cambia título por otro texto inocuo con apóstrofe y ampersand; compara representación y valor.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
