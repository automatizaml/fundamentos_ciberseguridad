# Laboratorio H — Row Level Security: álgebra, USING, WITH CHECK, FORCE y casos límite

[Índice](../README.md) · [Teoría](../08-rls.md) · [Código](../codigo/rls.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/rls.py
```

Salida observada:
```text
{'a': True, 'b': False, 'sin_permisiva': False, 'mover': False}
```

Algebra de modelo; no RLS real ni SQL ternario completo.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import rls as m; from modelo import preparar; a=m.Fila('"'"'A'"'"','"'"'borrador'"'"'); b=m.Fila('"'"'B'"'"','"'"'borrador'"'"'); assert m.politica('"'"'A'"'"',a,(False,True)); assert not m.politica('"'"'A'"'"',a,(True,),False); assert not m.politica('"'"'A'"'"',a,()); assert not m.cambio('"'"'A'"'"',a,b); print('"'"'OR, AND, denegación y cambio'"'"')'
```

Salida: `OR, AND, denegación y cambio`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k RLS -q
```

Resultado observado: 7 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Compara USING de fila anterior con WITH CHECK de nueva fila; continúa con taller nativo si tienes entorno propio.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
