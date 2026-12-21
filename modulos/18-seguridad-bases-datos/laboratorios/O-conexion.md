# Laboratorio O — Red, pg_hba.conf, TLS, SCRAM, secretos y conexión segura

[Índice](../README.md) · [Teoría](../15-conexion.md) · [Código](../codigo/conexion.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/conexion.py
```

Salida observada:
```text
{'base': [], 'defecto': ['tls', 'pool_max']}
```

Modelo declarativo no prueba conexión TLS/HBA.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import conexion as m; from modelo import preparar; assert m.revisar(m.BASE)==[]; assert '"'"'tls'"'"' in m.revisar({**m.BASE,'"'"'tls'"'"':'"'"'require'"'"'}); assert '"'"'pool_max'"'"' in m.revisar({**m.BASE,'"'"'pool_max'"'"':0}); print('"'"'baseline declarada'"'"')'
```

Salida: `baseline declarada`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Conexion -q
```

Resultado observado: 6 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Revisa ca_validada, host_validado y runtime; explica por qué require no equivale a verify-full.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
