# Laboratorio B — Inyección SQL: límites entre gramática y valores

[Índice](../README.md) · [Teoría](../02-parametros.md) · [Código](../codigo/parametros.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/parametros.py
```

Salida observada:
```text
{'apostrofe': [(1, "O'Reilly y Cía")], 'otro': []}
```

El título apostrofado es dato; no se altera la estructura SQL. El argumento tenant debe provenir de autorización.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import parametros as m; from modelo import preparar; c=preparar(); assert m.buscar(c,'"'"'A'"'"',"O'"'"'Reilly y Cía")==[(1,"O'"'"'Reilly y Cía")]; assert not m.buscar(c,'"'"'B'"'"',"O'"'"'Reilly y Cía"); assert c.execute('"'"'SELECT COUNT(*) FROM documento'"'"').fetchone()==(5,); c.close(); print('"'"'valor literal y cinco filas intactas'"'"')'
```

Salida: `valor literal y cinco filas intactas`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Parametros -q
```

Resultado observado: 6 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Cambia el valor a Plan 100%; observa correspondencia literal y prueba el otro ámbito.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
