# Laboratorio A — El motor relacional: del SQL al resultado

[Índice](../README.md) · [Teoría](../01-motor.md) · [Código](../codigo/motor.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/motor.py
```

Salida observada:
```text
{'A': {'plan': ['SEARCH documento USING INDEX sqlite_autoindex_documento_1 (tenant=? AND id=?)'], 'filas': [(1, "O'Reilly y Cía")]}, 'B': {'plan': ['SEARCH documento USING INDEX sqlite_autoindex_documento_1 (tenant=? AND id=?)'], 'filas': [(1, 'Contrato B')]}}
```

El plan de SQLite usa el índice compuesto, pero el resultado depende de los argumentos. No prueba RLS.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import motor as m; from modelo import preparar; a=m.observar('"'"'A'"'"',1); b=m.observar('"'"'B'"'"',1); assert a['"'"'plan'"'"']==b['"'"'plan'"'"'] and a['"'"'filas'"'"']!=b['"'"'filas'"'"']; assert m.observar('"'"'A'"'"',4)['"'"'filas'"'"']==[]; print('"'"'plan estable; ámbito diferente'"'"')'
```

Salida: `plan estable; ámbito diferente`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Motor -q
```

Resultado observado: 4 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Compara A/1, B/1 y A/4; anota qué observación es estructura y cuál dato.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
