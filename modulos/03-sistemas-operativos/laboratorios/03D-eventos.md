# 03-D — Eventos de servicios y líneas rechazadas

[Índice](../README.md) · [Teoría](../07-servicios-y-log.md) · [Código](../codigo/eventos.py) · [Datos ficticios](../datos/eventos.jsonl)

**Tiempo:** 60–75 min. **Alcance:** JSONL de SAD, no journal real ni Windows Event Log. Python estándar, sin red.

```bash
python3 codigo/eventos.py
```

Resultado:
```json
{
  "totales": {"backup-demo": 3, "portal-demo": 2},
  "errores": {"backup-demo": 1},
  "lineas_rechazadas": [6]
}
```

Cada línea representa un evento independiente. parsear exige exactamente las claves declaradas, valores de cadena, servicios/eventos/estados conocidos y fecha de zona UTC. La línea 6 viola contrato de fecha. resumir usa Counter por servicio y registra números de línea rechazados. Si se descartara silenciosamente esa fila, la calidad del registro quedaría sin evidencia. No es un parser de logs de producción (no limita tamaño de línea o archivo, no prueba autenticidad ni valida unicidad de claves JSON).

## Experimentar con registros en memoria

```python
import sys, json
sys.path.insert(0, "codigo")
from eventos import resumir
base = {"utc": "2026-01-01T00:00:00Z", "servicio": "portal-demo",
        "evento":"verificacion", "estado":"ok"}
lineas = [json.dumps(base), json.dumps({**base, "estado":"error"}),
          json.dumps({**base, "utc":"2026-01-01T00:00:00"}), "no-json"]
r = resumir(lineas)
assert r["totales"] == {"portal-demo": 2}
assert r["errores"] == {"portal-demo": 1}
assert r["lineas_rechazadas"] == [3, 4]
print(r)
```

La tasa de error entre eventos válidos de ese servicio es 1/2, no una tasa de disponibilidad medida por tiempo. ¿Qué denominador necesitarías para medir transacciones? ¿Y para medir cobertura de logs?

## Desafío

En copia local agrega contador de registros válidos por tipo de evento y alerta didáctica ante una o más líneas rechazadas. No interpretes mensajes como código. Si falta un campo, registra el rechazo; no inventes una fecha. Propón una política de no almacenar secretos y un límite de entrada para futuras versiones. Ejecuta suite. **Evidencia:** salida original, resultados de prueba, definición del denominador y dos razones por las que no prueba que un sistema esté comprometido.
