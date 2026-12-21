# Laboratorio R — Disponibilidad, planes, cuotas, índices y límites de recursos

[Índice](../README.md) · [Teoría](../18-presupuesto.md) · [Código](../codigo/presupuesto.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/presupuesto.py
```

Salida observada:
```text
[True, False, False]
```

Límites sintéticos, no benchmark ni carga.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import presupuesto as m; from modelo import preparar; assert m.admitir(100,50,31,5); assert not m.admitir(101,50,31,5); assert not m.admitir(100,50,31,6); print('"'"'fronteras de presupuesto'"'"')'
```

Salida: `fronteras de presupuesto`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Presupuesto -q
```

Resultado observado: 6 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Diseña presupuesto para exportaciones, distinguir límite de filas y costo estimado.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
