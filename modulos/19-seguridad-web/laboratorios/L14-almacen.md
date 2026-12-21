# Laboratorio 14 — Nombres, rutas, traversal y almacenamiento de objetos por tenant

[Índice](../README.md) · [Teoría](../14-almacen.md) · [Código](../codigo/almacen.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/almacen.py
```

Salida observada:
```text
{'longitud_id': 36, 'bytes': 17, 'coincide': True, 'sha256': 'c9c686f68646bfeceb4c018aa482d11680ef47d16cc2dd977b49afcecdf1c230', 'privado': True, 'en_base': True}
```

Archivo efímero propio en POSIX, nombre servidor, no bucket ni persistencia.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import almacen as m; import hashlib; r=m.guardar(b'"'"'aula'"'"'); assert r['"'"'coincide'"'"'] and r['"'"'en_base'"'"'] and r['"'"'privado'"'"']; assert r['"'"'sha256'"'"']==hashlib.sha256(b'"'"'aula'"'"').hexdigest(); print('"'"'almacén temporal propio y digest'"'"')'
```

Salida observada: `almacén temporal propio y digest`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Almacen -q
```

Resultado observado: 6 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_web.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Dibuja relación tenant/doc_id con object_id y política de acceso; no usar nombre de cliente como ruta.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
