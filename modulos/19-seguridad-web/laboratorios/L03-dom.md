# Laboratorio 03 — JavaScript, DOM, fuentes y sumideros: prevención en frontend

[Índice](../README.md) · [Teoría](../03-dom.md) · [Código](../frontend/dom.mjs)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
node frontend/dom.mjs
```

Salida observada:
```text
{"texto":"Informe <Q1> & cierre","enlace":"/portal/documentos","mismo":false}
```

Node verifica la llamada al setter textContent sobre doble de nodo y URL.origin real; no existe DOM/browser real.

## 2. Oráculo comprobado

```bash
node --input-type=module -e 'import assert from '"'"'node:assert/strict'"'"'; import {ponerTexto} from '"'"'./frontend/dom.mjs'"'"'; const n={textContent:'"'"''"'"'}; ponerTexto(n,'"'"'A & B'"'"'); assert.equal(n.textContent,'"'"'A & B'"'"'); console.log('"'"'texto asignado'"'"');'
```

Salida observada: `texto asignado`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
node --test frontend/dom.test.mjs
```

Resultado observado: 9 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../frontend/dom.test.mjs); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Compara asignar texto a un nodo versus interpretar un string como markup. Describe pruebas que requieren navegador.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
