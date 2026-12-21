# Laboratorio W — SQLSTATE, errores, observabilidad y tratamiento de fallos

[Índice](../README.md) · [Teoría](../23-errores.md) · [Código](../codigo/errores.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/errores.py
```

Salida observada:
```text
{'40001': (503, 'REINTENTO_TRANSACCION'), '40P01': (503, 'REINTENTO_TRANSACCION'), '23505': (409, 'CONFLICTO'), '42501': (403, 'DENEGADO'), '57014': (503, 'CONSULTA_CANCELADA'), 'OTRO': (500, 'ERROR')}
```

SQLSTATE de fixture; no se generó en PG.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import errores as m; from modelo import preparar; assert m.traducir('"'"'40001'"'"')==(503,'"'"'REINTENTO_TRANSACCION'"'"'); assert m.traducir('"'"'42501'"'"')==(403,'"'"'DENEGADO'"'"'); assert m.traducir('"'"'x'"'"')==(500,'"'"'ERROR'"'"'); print('"'"'categorías y sin mensajes internos'"'"')'
```

Salida: `categorías y sin mensajes internos`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Errores -q
```

Resultado observado: 5 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Clasifica 23505, 40P01 y 57014; decide cuáles permiten reintento y qué comprobar.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
