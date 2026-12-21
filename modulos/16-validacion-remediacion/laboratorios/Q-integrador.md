# Laboratorio Q — Integrador

[Volver al módulo](../README.md) · [Teoría](../18-integrador.md) · [Código](../codigo/integrador.py)

## Objetivo, alcance y arquitectura

Ejecutar doce contratos reales sobre la aplicación en memoria. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

ejecutar comprueba estado, campos y contenido, fila cambiada, evento y manifiesto; mantiene denominador fijo.

## Demostración verificada

```bash
python3 -B codigo/integrador.py
```

Salida obtenida (en integración se resume):

```text
(Salida JSON extensa; resumen: {'plan': 12, 'ejecutados': 12, 'pasa': 12, 'falla': 0, 'bloqueado': 0, 'pendiente': 0, 'cobertura': 1.0, 'pasa_sobre_ejecutados': 1.0, 'pasa_sobre_plan': 1.0})
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from integrador import ejecutar
from evidencia import verificar
r=ejecutar()
assert r["resumen"]["plan"]==12
assert r["resumen"]["pasa"]==12
assert verificar(r["casos"],r["manifiesto"])
c=next(x for x in r["casos"] if x["caso"]=="C-06")
assert c["observacion"]["estado"]==503
assert c["observacion"]["cambios"]==c["observacion"]["eventos"]==0
print(r["resumen"])
PY
```

Salida comprobada:

```text
{'plan': 12, 'ejecutados': 12, 'pasa': 12, 'falla': 0, 'bloqueado': 0, 'pendiente': 0, 'cobertura': 1.0, 'pasa_sobre_ejecutados': 1.0, 'pasa_sobre_plan': 1.0}
```

Conserva resultados y límites. El ejercicio no prueba una versión vulnerable anterior, autenticación real ni protocolos de red.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Integrador -v
```

El filtro equivalente en modo quiet ejecutó 3 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
