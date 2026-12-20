# 04-A — Inventario validado y regla de revisión

[Índice](../README.md) · [Teoría](../01-python-y-datos.md) · [Código](../codigo/inventario.py)

**Tiempo:** 60–90 min. **Alcance:** tres activos ficticios representados en listas de diccionarios. No enumera el equipo ni consulta redes. Python 3.10+. Desde la raíz del repositorio:

```bash
cd modulos/04-programacion
python3 codigo/inventario.py
```

En Windows sustituye python3 por py -3 o python si es el intérprete adecuado. Salida comprobada:

```json
{"total": 3, "revisar": ["AS-001"]}
```

La condición de revisión es criticidad >= 4 y respaldo no verificado. No representa una puntuación científica de riesgo.

## Leer el código

- La expresión regular ID compilada exige AS- y tres dígitos ASCII usando fullmatch.
- validar exige diccionario con claves exactas, tipos y dominios. True no se acepta como criticidad aun cuando bool deriva de int.
- Activo es dataclass congelada y tiene anotaciones. Las anotaciones no sustituyen validación.
- evaluar usa set para detectar duplicados y produce salida ordenada. El inventario completo se rechaza ante primera entrada contraria al contrato.

## Probar la frontera

Desde el módulo abre Python:

```python
import sys
sys.path.insert(0, "codigo")
from inventario import validar, evaluar, EJEMPLO
a = EJEMPLO[0]
assert evaluar([{**a, "criticidad": 4}])["revisar"] == ["AS-001"]
assert evaluar([{**a, "criticidad": 3}])["revisar"] == []
for d in ({**a, "criticidad": 0}, {**a, "criticidad": True},
          {**a, "respaldo_verificado": "false"}):
    try:
        validar(d)
    except ValueError:
        print("Rechazo esperado")
    else:
        raise AssertionError("Aceptó dato inválido")
```

Predice antes de ejecutar. La regla de negocio es independiente del criterio de formato.

## Ampliación

En una copia local, implementa un resumen por tipo de activo y una regla de revisión que identifique falsos (no verificado) independientemente de criticidad. Conserva ambos indicadores con nombres distintos y explica la diferencia. Agrega caso de ID duplicado; comprueba que no se cuentan dos activos con la misma identidad. ¿Qué harías si necesitas un reporte parcial? Define contrato para rechazos visibles (el CSV del próximo laboratorio usa esa política).

Ejecuta `python3 -m unittest discover -s tests -v`. **Evidencia:** tabla de casos y resultados, código modificado, límites. No uses inventarios reales. Recuperación: vuelve al código original y descarta copia, no cambios de sistema.
