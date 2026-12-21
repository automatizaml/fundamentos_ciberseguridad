# Laboratorio M — Vistas, proyecciones, permisos de columnas y exposición indirecta

[Índice](../README.md) · [Teoría](../13-vistas.md) · [Código](../codigo/vistas.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/vistas.py
```

Salida observada:
```text
{'columnas': ['id', 'estado'], 'filas': [(1, 'borrador'), (2, 'borrador'), (3, 'firmado')]}
```

Vista y SELECT SQLite real; no permisos de columna/rol.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import vistas as m; from modelo import preparar; r=m.ejemplo(); assert r['"'"'columnas'"'"']==['"'"'id'"'"','"'"'estado'"'"']; assert len(r['"'"'filas'"'"'])==3; print('"'"'proyección cerrada'"'"')'
```

Salida: `proyección cerrada`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Vistas -q
```

Resultado observado: 2 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Diseña otra proyección con versión; decide qué columnas no deberían estar.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
