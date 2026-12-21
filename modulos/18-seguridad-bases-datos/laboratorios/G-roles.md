# Laboratorio G — Roles PostgreSQL, ownership, GRANT, REVOKE y mínimo privilegio

[Índice](../README.md) · [Teoría](../07-roles.md) · [Código](../codigo/roles.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/roles.py
```

Salida observada:
```text
{'api_select': True, 'api_ddl': False, 'runtime_minimo': True}
```

Matriz simplificada; no evidencia de ACL efectiva PostgreSQL.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import roles as m; from modelo import preparar; assert m.permite('"'"'api'"'"','"'"'select'"'"') and not m.permite('"'"'api'"'"','"'"'truncate'"'"'); assert m.revisar('"'"'api'"'"',(False,False,False)); assert not m.revisar('"'"'api'"'"',(False,True,False)); print('"'"'mínimo y atributos'"'"')'
```

Salida: `mínimo y atributos`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Roles -q
```

Resultado observado: 7 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Dibuja roles owner, migrator, api, reporte y worker; indica grants y atributos prohibidos.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
