# Laboratorio J — Integridad referencial y reglas de negocio: claves compuestas, NULL y restricciones

[Índice](../README.md) · [Teoría](../10-restricciones.md) · [Código](../codigo/restricciones.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/restricciones.py
```

Salida observada:
```text
{'valido': 'PASA', 'referencia_cruzada': 'DENEGADO', 'duplicado': 'DENEGADO', 'integridad': []}
```

La FK aplica realmente; la referencia A/4 no tiene padre aunque B/4 exista.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import restricciones as m; from modelo import preparar; c=preparar(); assert m.agregar(c,'"'"'A'"'"',1,2)=='"'"'PASA'"'"'; assert m.agregar(c,'"'"'A'"'"',4,1)=='"'"'DENEGADO'"'"'; assert not c.execute('"'"'PRAGMA foreign_key_check'"'"').fetchall(); c.close(); print('"'"'FK compuesta e integridad'"'"')'
```

Salida: `FK compuesta e integridad`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Restricciones -q
```

Resultado observado: 5 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Prueba otro fragmento de B/1 con id 2 y duplicado B/1/id1; predice resultado.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
