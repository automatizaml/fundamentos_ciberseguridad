# 04-B — Parser de logs y validación semántica

[Índice](../README.md) · [Teoría](../03-expresiones-regulares.md) · [Código](../codigo/lector_logs.py) · [Muestra](../datos/eventos-mixto.log)

**Tiempo:** 75–100 min. **Alcance:** exclusivamente registros inventados de dos servicios. Sin acceso a journal ni Event Log reales.

```bash
python3 codigo/lector_logs.py
```

Salida verificada:
```json
{
  "observados": {"backup-demo": 3, "portal-demo": 3},
  "errores": {"backup-demo": 2, "portal-demo": 1},
  "rechazos": [7, 8]
}
```

Lee el fixture: la línea 7 tiene fecha inválida (30 de febrero); la 8 tiene latencia 60001, supera máximo. Ambas tienen sintaxis aproximada a un registro correcto. El regex por sí solo no detecta calendario ni rango. El programa limita bytes del archivo, número de filas y caracteres por línea antes de aplicar patrón. Usa splitlines(), que reconoce varios separadores Unicode; en un protocolo real especifica delimitadores exactos y política de líneas vacías.

## Experimentar

```python
import sys
sys.path.insert(0, "codigo")
from lector_logs import registro, resumen
r = "2026-01-01T12:00:00Z servicio=portal-demo estado=OK ms=50"
print(registro(r))
for variante in (r + " extra", r.replace("ms=50", "ms=60001"),
                 r.replace("01-01", "02-30")):
    try:
        registro(variante)
    except ValueError:
        print("Rechazo esperado")
    else:
        raise AssertionError("Aceptó dato inválido")
print(resumen("\n".join([r, r.replace("estado=OK", "estado=ERROR"), r+" extra"])))
```

Resultado del resumen propio: dos observados de portal-demo, un error, rechazo [3]. No se registran líneas completas inválidas (minimiza exposición); solo ordinal. Un analizador de producción requiere políticas de autenticidad, latencia, duplicados y calidad de timestamp; nuestro conteo no deduplica eventos.

## Ampliación

En una copia del programa, agrega latencia máxima por servicio sobre registros válidos, con una política explícita para cero observaciones. Usa una prueba de 0 ms, 60000 ms y 60001 ms. ¿Por qué 60000 admitido no significa que la operación fue exitosa? Diseña un indicador de rechazo y explica el denominador.

**Evidencia:** desglose del patrón, salida original/propia y pruebas de forma/rango. Si falla, examina formato y zona; no elimines validaciones para aceptar todo. Consulta [regex](../anexos/B-regex.md).
