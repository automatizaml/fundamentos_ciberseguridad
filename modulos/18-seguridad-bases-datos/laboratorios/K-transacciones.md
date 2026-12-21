# Laboratorio K — ACID, WAL, estados de negocio, atomicidad y transacciones

[Índice](../README.md) · [Teoría](../11-transacciones.md) · [Código](../codigo/transacciones.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/transacciones.py
```

Salida observada:
```text
{'rollback': ('borrador', 1), 'firma': 'PASA', 'repetir': 'NO_APLICADO', 'B': ('borrador', 1), 'eventos': 1}
```

Estado y evento son atómicos en SQLite; firma lógica no criptográfica.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import transacciones as m; from modelo import preparar; from identidad import resolver; c=preparar(); a=resolver('"'"'ana'"'"','"'"'A'"'"'); exec("try:\n m.firmar(c,a,1,1,True)\nexcept RuntimeError: pass"); assert m.estado(c,'"'"'A'"'"',1)==('"'"'borrador'"'"',1); assert m.firmar(c,a,1,1)=='"'"'PASA'"'"'; assert m.firmar(c,a,1,1)=='"'"'NO_APLICADO'"'"'; assert m.estado(c,'"'"'B'"'"',1)==('"'"'borrador'"'"',1); assert c.execute('"'"'SELECT count(*) FROM evento'"'"').fetchone()==(1,); c.close(); print('"'"'rollback, firma y no duplicación'"'"')'
```

Salida: `rollback, firma y no duplicación`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Transacciones -q
```

Resultado observado: 8 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Prueba lector y versión obsoleta en una conexión nueva; verifica cero eventos.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
