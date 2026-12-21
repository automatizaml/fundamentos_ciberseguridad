# Laboratorio C — SQL dinámico controlado, orden, filtros e identificadores

[Índice](../README.md) · [Teoría](../03-dinamica.md) · [Código](../codigo/dinamica.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/dinamica.py
```

Salida observada:
```text
{'consulta': ('SELECT id,titulo,version FROM documento WHERE tenant=? ORDER BY version DESC,id ASC LIMIT ?', ('A', 2)), 'filas': [(3, 'Plan_2026', 2), (1, "O'Reilly y Cía", 1)]}
```

Sólo opciones conocidas participan en gramática; límite y tenant son datos.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import dinamica as m; from modelo import preparar; c=preparar(); assert [x[0] for x in m.listar(c,'"'"'A'"'"','"'"'version'"'"','"'"'desc'"'"',2)]==[3,1]; assert m.construir('"'"'B'"'"','"'"'id'"'"','"'"'asc'"'"',1)[1]==('"'"'B'"'"',1); c.close(); print('"'"'fragmentos fijos y parámetros'"'"')'
```

Salida: `fragmentos fijos y parámetros`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Dinamica -q
```

Resultado observado: 7 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Prueba las seis combinaciones permitidas de orden/dirección y una opción desconocida; exige ValueError en el último caso.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
