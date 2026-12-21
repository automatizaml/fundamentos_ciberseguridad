# Laboratorio N — ORM, FastAPI, SQLAlchemy, Odoo y consultas parametrizadas

[Índice](../README.md) · [Teoría](../14-orm.md) · [Código](../codigo/orm.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/orm.py
```

Salida observada:
```text
{'A1': {'id': 1, 'titulo': "O'Reilly y Cía", 'estado': 'borrador'}, 'A4': None, 'B1': {'id': 1, 'titulo': 'Contrato B', 'estado': 'borrador'}}
```

Contrato de repositorio DB-API, no SQLAlchemy/Odoo instalados.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import orm as m; from modelo import preparar; from identidad import resolver; c=preparar(); r=m.Repositorio(c); assert r.obtener(resolver('"'"'ana'"'"','"'"'A'"'"'),4) is None; assert r.obtener(resolver('"'"'bea'"'"','"'"'B'"'"'),4)['"'"'id'"'"']==4; assert set(r.obtener(resolver('"'"'ana'"'"','"'"'A'"'"'),1))=={'"'"'id'"'"','"'"'titulo'"'"','"'"'estado'"'"'}; c.close(); print('"'"'DTO y alcance'"'"')'
```

Salida: `DTO y alcance`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k ORM -q
```

Resultado observado: 5 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Cambia recurso 1 y observa que A y B tienen títulos diferentes; revisa DTO.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
