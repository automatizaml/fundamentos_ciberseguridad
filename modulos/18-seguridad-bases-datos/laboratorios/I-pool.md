# Laboratorio I — Contexto de tenant, variables transaccionales y pooling

[Índice](../README.md) · [Teoría](../09-pool.md) · [Código](../codigo/pool.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/pool.py
```

Salida observada:
```text
{'primero': 'A', 'entre': None, 'segundo': 'B', 'final': None}
```

El finally libera contexto de objeto de aula, no una conexión real.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import pool as m; from modelo import preparar; p=m.Pool(); assert p.contexto is None; exec("try:\n with p.transaccion('"'"'ana'"'"','"'"'A'"'"'):\n  assert p.contexto=='"'"'A'"'"'\n  raise RuntimeError('"'"'aula'"'"')\nexcept RuntimeError: pass"); assert p.contexto is None and not p.activo; print('"'"'limpieza tras fallo'"'"')'
```

Salida: `limpieza tras fallo`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Pool -q
```

Resultado observado: 4 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Comprueba que una segunda transacción B obtiene B y que la reentrada se deniega.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
