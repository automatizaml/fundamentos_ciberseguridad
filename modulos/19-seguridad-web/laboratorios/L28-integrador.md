# Laboratorio 28 — Proyecto integrador: defensa en profundidad del portal documental

[Índice](../README.md) · [Teoría](../28-integrador.md) · [Código](../codigo/integrador.py)

**Alcance:** sólo fixtures del módulo, sin servicios ni credenciales reales. Python 3.12.16; Node 24.24.0 para DOM de modelo; FastAPI/Starlette/HTTPX instalados para 27/28, ASGI exclusivamente en memoria. No abrir sockets, navegador o archivos externos; almacén crea y elimina su propio directorio temporal. No ejecutar la API como servidor.

## 1. Ejecutar demostración

```bash
python3 -B codigo/integrador.py
```

Salida observada:
```text
{'controles': {'html': 'PASA_LOCAL', 'bloques': 'PASA_LOCAL', 'csrf_token': 'PASA_LOCAL', 'contrato_peticion': 'PASA_LOCAL', 'cors_modelo': 'PASA_LOCAL', 'egreso_modelo': 'PASA_LOCAL', 'carga': 'PASA_LOCAL', 'zip': 'PASA_LOCAL', 'cuarentena_modelo': 'PASA_LOCAL', 'objeto': 'PASA_LOCAL', 'descarga': 'PASA_LOCAL', 'cache': 'PASA_LOCAL', 'capacidad': 'PASA_LOCAL', 'asgi': 'PASA_LOCAL', 'navegador_csp': 'NO_EJECUTADO', 'navegador_csrf_cookies': 'NO_EJECUTADO', 'egreso_dns_tls_real': 'NO_EJECUTADO', 'av_cdr_real': 'NO_EJECUTADO', 'auth_sesion_real': 'NO_EJECUTADO', 'almacen_produccion': 'NO_EJECUTADO'}, 'locales_pasan': 14, 'total': 20, 'gate': 'PENDIENTE'}
```

Evidencia local y de modelo; no aprobación de producción.

## 2. Oráculo comprobado

```bash
PYTHONPATH=codigo python3 -B -c 'import integrador as m; r=m.ejecutar(); assert r['"'"'locales_pasan'"'"']==14 and r['"'"'total'"'"']==20 and r['"'"'gate'"'"']=='"'"'PENDIENTE'"'"'; assert sum(x=='"'"'NO_EJECUTADO'"'"' for x in r['"'"'controles'"'"'].values())==6; print('"'"'14/20, seis pendientes'"'"')'
```

Salida observada: `14/20, seis pendientes`. Si una aserción falla, detener y revisar.

## 3. Pruebas positivas y negativas

```bash
python3 -B -m unittest discover -s tests -k Integrador -q
```

Resultado observado: 5 pruebas/métodos coincidentes, aprobados. Revisar [pruebas](../tests/test_asgi.py); verificar que no se ejecutaron cero.

## 4. Variar el caso y explicar

Completa responsable, método y evidencia para seis pendientes.

## 5. Evidencia y recuperación

Registra versión, comando, caso, resultado y límite. No cambiar oráculos para obtener verde sin comprender. Cada ejecución crea sus datos de aula; cerrar el proceso y no conservar credenciales, bytes privados o identificadores reales.
