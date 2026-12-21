# Laboratorio L — MVCC, aislamiento, bloqueo, control optimista y reintentos

[Índice](../README.md) · [Teoría](../12-concurrencia.md) · [Código](../codigo/concurrencia.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/concurrencia.py
```

Salida observada:
```text
{'lecturas': [1, 1], 'actualizaciones': [1, 0], 'final': 2}
```

Dos conexiones reales a un archivo temporal; no hilos ni niveles PostgreSQL.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import concurrencia as m; from modelo import preparar; r=m.ejecutar(); assert r=={'"'"'lecturas'"'"':[1,1],'"'"'actualizaciones'"'"':[1,0],'"'"'final'"'"':2}; print('"'"'CAS entre dos conexiones'"'"')'
```

Salida: `CAS entre dos conexiones`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Concurrencia -q
```

Resultado observado: 3 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Repite dos veces; explica por qué el segundo escritor observa un conflicto de versión.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
