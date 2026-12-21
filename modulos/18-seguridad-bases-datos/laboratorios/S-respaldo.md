# Laboratorio S — Cifrado, copias, restauración, WAL y Point-In-Time Recovery

[Índice](../README.md) · [Teoría](../19-respaldo.md) · [Código](../codigo/respaldo.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/respaldo.py
```

Salida observada:
```text
{'restaurado': True, 'origen_cambio': True, 'copia_independiente': True}
```

Copia SQLite entre dos conexiones en memoria. No pg_dump/PITR ni cifrado.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import respaldo as m; from modelo import preparar; r=m.ejemplo(); assert r=={'"'"'restaurado'"'"':True,'"'"'origen_cambio'"'"':True,'"'"'copia_independiente'"'"':True}; print('"'"'restore independiente'"'"')'
```

Salida: `restore independiente`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Respaldo -q
```

Resultado observado: 3 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Especifica qué métricas RPO/RTO y qué datos/hash necesitas en prueba PG futura.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
