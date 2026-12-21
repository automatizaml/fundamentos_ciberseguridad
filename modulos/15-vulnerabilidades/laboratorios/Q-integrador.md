# Laboratorio Q — Cartera de cuatro avisos ficticios

[Volver al módulo](../README.md) · [Código](../codigo/integrador.py) · [Pruebas](../tests/test_vulnerabilidades.py)

## Objetivo, requisitos y alcance

El JSON fijo separa gravedad calculada (3.1) de política de remediación y datos preanalizados. LAB-0001 y LAB-0002 tienen P1 por razones distintas y LAB-0003 no tiene score. Trabajar desde la raíz del módulo, con Python 3.12 y datos sintéticos. Solo E usa dpkg como comparador sin IO de inventario; no requiere root. Ningún programa conecta a una red, prueba servicios reales, ejecuta explotación ni altera infraestructura.

## Demostración inicial

```bash
python3 -B codigo/integrador.py
```

Salida de referencia obtenida localmente:

```text
{"corte": "2026-12-20T12:00:00+00:00", "decisiones": {"P1": 2, "P3": 1, "VALIDAR": 1}, "filas": [{"activo": "VM1", "base": "6.1", "decision": "P1", "id": "LAB-0001", "severidad": "media"}, {"activo": "VM2", "base": "9.8", "decision": "P1", "id": "LAB-0002", "severidad": "critica"}, {"activo": "VM3", "base": null, "decision": "VALIDAR", "id": "LAB-0003", "severidad": null}, {"activo": "VM4", "base": "1.6", "decision": "P3", "id": "LAB-0004", "severidad": "baja"}], "sin_score": 1, "total": 4}
```

## Experimento guiado

Lee cuatro resultados y comprueba que un score medio puede producir P1. No modifiques el fixture; reproduce el caso variando objetos del modelo prioridad.

```bash
PYTHONPATH=codigo python3 -B -c "import integrador as m; r=m.ejecutar(); assert r['total']==4 and r['sin_score']==1 and r['decisiones']=={'P1':2,'VALIDAR':1,'P3':1}; assert r['filas'][0]['severidad']=='media'"
```

Retorno cero sin salida indica aserciones satisfechas. No interpretar como prueba de infraestructura. En caso de diferencia, revisar versión/módulo importado y datos de aula.

## Regresión

```bash
python3 -B -m unittest discover -s tests -k IntegracionTest -v
```

Registro del filtro de esta clase (modo quiet):
```text
----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK
```

## Entrega, recuperación y evaluación

- Conserva identificación de script, versión y código de retorno, resultado y oráculo.
- Explica el flujo de entrada → condición → salida, qué ocurre ante la variante negativa y qué evidencia adicional sería necesaria en un contexto real.
- Diferencia desconocido, falso, conflicto o error de ejecución según corresponda. No fabricarlos como cero.
- Si experimentas con cambios de datos, realiza una copia local; conserva los fixtures de referencia y ejecuta regresión al volver. No hay instalación, servicio, archivo sensible ni estado global que revertir.
- Se evalúa explicación, reproducción, prueba negativa y prudencia de interpretación; no se aceptan conclusiones de afectación real.
