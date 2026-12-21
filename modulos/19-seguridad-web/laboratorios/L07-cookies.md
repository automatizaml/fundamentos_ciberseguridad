# Laboratorio 07 — Cookies, sesión, SameSite, Secure, HttpOnly y atributos

[Índice](../README.md) · [Teoría](../07-cookies.md) · [Código](../codigo/cookies.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/cookies.py
```

Salida observada:
```text
{'base': [], 'defecto': ['secure', 'domain']}
```

Modelo de atributos, no cookie emitida ni navegador.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import cookies as m; assert not m.revisar(m.BASE); assert m.revisar({**m.BASE,'"'"'secure'"'"':False,'"'"'domain'"'"':'"'"'lab.test'"'"'})==['"'"'secure'"'"','"'"'domain'"'"']; print('"'"'contrato de atributos'"'"')'
```

Salida observada: `contrato de atributos`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Cookies -q
```

Resultado observado: 7 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Compara Lax/Strict según flujo de usuario y por qué HttpOnly no resuelve XSS.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
