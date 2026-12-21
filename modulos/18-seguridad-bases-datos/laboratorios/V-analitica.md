# Laboratorio V — BI, People Analytics, consultas agregadas y privacidad

[Índice](../README.md) · [Teoría](../22-analitica.md) · [Código](../codigo/analitica.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/analitica.py
```

Salida observada:
```text
{'A': [('borrador', 2)], 'B': [('borrador', 2)]}
```

HAVING acota grupos, no garantiza anonimato.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import analitica as m; from modelo import preparar; from identidad import resolver; c=preparar(); assert m.resumen(c,resolver('"'"'ana'"'"','"'"'A'"'"'),2)==[('"'"'borrador'"'"',2)]; assert m.resumen(c,resolver('"'"'ana'"'"','"'"'A'"'"'),4)==[]; c.close(); print('"'"'agregados antes de publicar'"'"')'
```

Salida: `agregados antes de publicar`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Analitica -q
```

Resultado observado: 3 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Prueba umbral 1 sobre A; explica riesgo de comparar resultados.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
