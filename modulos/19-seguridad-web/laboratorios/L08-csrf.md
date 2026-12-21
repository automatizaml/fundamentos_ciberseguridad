# Laboratorio 08 — CSRF: intención autenticada, tokens y separación de sesión

[Índice](../README.md) · [Teoría](../08-csrf.md) · [Código](../codigo/csrf.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/csrf.py
```

Salida observada:
```text
{'propio': True, 'otra': False, 'ausente': False, 'revocado': False}
```

Tokens aleatorios reales de fixture, no login ni cookies.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import csrf as m; c=m.Tokens(); a=c.emitir('"'"'sesion-A'"'"'); c.emitir('"'"'sesion-B'"'"'); assert c.verificar('"'"'sesion-A'"'"',a) and not c.verificar('"'"'sesion-B'"'"',a); c.revocar('"'"'sesion-A'"'"'); assert not c.verificar('"'"'sesion-A'"'"',a); print('"'"'token vinculado y revocado'"'"')'
```

Salida observada: `token vinculado y revocado`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k CSRF -q
```

Resultado observado: 8 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Emite nuevo token para misma sesión y verifica invalidación del anterior. No imprimir valores.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
