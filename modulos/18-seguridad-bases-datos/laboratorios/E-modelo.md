# Laboratorio E — Diseño multitenant: claves, modelos, fronteras y autoridad

[Índice](../README.md) · [Teoría](../05-modelo.md) · [Código](../codigo/modelo.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/modelo.py
```

Salida observada:
```text
{'filas': [('A', 3), ('B', 2)], 'fk': 1}
```

PK y FK compuesta se aplican en SQLite; no existen roles PG.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import modelo as m; from modelo import preparar; c=m.preparar(); assert c.execute('"'"'PRAGMA foreign_keys'"'"').fetchone()==(1,); assert c.execute('"'"'SELECT tenant,count(*) FROM documento GROUP BY tenant ORDER BY tenant'"'"').fetchall()==[('"'"'A'"'"',3),('"'"'B'"'"',2)]; c.close(); print('"'"'esquema y fixture'"'"')'
```

Salida: `esquema y fixture`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Modelo -q
```

Resultado observado: 7 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Dibuja el par tenant/id y explica por qué ambos tenants pueden tener documento 1.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
