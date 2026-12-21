# Laboratorio T — Migraciones seguras, DDL, índices, compatibilidad y rollback

[Índice](../README.md) · [Teoría](../20-migracion.md) · [Código](../codigo/migracion.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/migracion.py
```

Salida observada:
```text
{'rollback': True, 'columna': True, 'filas': 5}
```

Demuestra esa operación SQLite, no todo DDL PG.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import migracion as m; from modelo import preparar; c=preparar(); exec("try:\n m.migrar(c,True)\nexcept RuntimeError: pass"); assert '"'"'revision'"'"' not in m.columnas(c); m.migrar(c); assert c.execute("SELECT count(*) FROM documento WHERE revision='"'"'v1'"'"'").fetchone()==(5,); c.close(); print('"'"'DDL rollback y commit'"'"')'
```

Salida: `DDL rollback y commit`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Migracion -q
```

Resultado observado: 3 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Describe una migración expand/contract que agrega campo a documento sin afectar clientes antiguos.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
