# Laboratorio D — LIKE, patrones, Unicode, tipos y semántica de búsqueda

[Índice](../README.md) · [Teoría](../04-busqueda.md) · [Código](../codigo/busqueda.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/busqueda.py
```

Salida observada:
```text
{'porcentaje': [(2, 'Plan 100%')], 'guion': [(3, 'Plan_2026')], 'plan': []}
```

El patrón de búsqueda controla semántica LIKE además de enlace SQL.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import busqueda as m; from modelo import preparar; c=preparar(); assert m.buscar(c,'"'"'A'"'"','"'"'%'"'"')==[(2,'"'"'Plan 100%'"'"')]; assert m.buscar(c,'"'"'A'"'"','"'"'_'"'"')==[(3,'"'"'Plan_2026'"'"')]; assert m.patron('"'"'!'"'"')=='"'"'%!!%'"'"'; c.close(); print('"'"'comodines literales'"'"')'
```

Salida: `comodines literales`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Busqueda -q
```

Resultado observado: 6 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Busca Plan en A y B y predice resultados; distingue % literal del comodín añadido por programa.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
