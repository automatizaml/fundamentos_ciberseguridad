# Laboratorio 16 — Cuarentena, antivirus, CDR y promoción por identidad de bytes

[Índice](../README.md) · [Teoría](../16-cuarentena.md) · [Código](../codigo/cuarentena.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/cuarentena.py
```

Salida observada:
```text
{'valido': 'APTO_MODELO', 'distinto': 'ARTEFACTO_DISTINTO', 'sin_revision': 'PENDIENTE'}
```

Scanner/resultado ficticios; no AV/CDR; no se libera archivo real.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import cuarentena as m; import hashlib; b=b'"'"'aula'"'"'; r=m.Revision(hashlib.sha256(b).hexdigest(),'"'"'scanner-fixture-v1'"'"','"'"'LIMPIO_MODELO'"'"'); assert m.evaluar(b,r,True)=='"'"'APTO_MODELO'"'"' and m.evaluar(b,None,True)=='"'"'PENDIENTE'"'"' and m.evaluar(b'"'"'otro'"'"',r,True)=='"'"'ARTEFACTO_DISTINTO'"'"'; print('"'"'evidencia por digest'"'"')'
```

Salida observada: `evidencia por digest`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Cuarentena -q
```

Resultado observado: 6 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Dibuja transiciones y caso de scanner no disponible; nunca convertir error en limpio.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
