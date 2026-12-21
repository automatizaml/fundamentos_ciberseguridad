# Laboratorio Q — Auditoría, seguridad de logs, métricas y detección de deriva

[Índice](../README.md) · [Teoría](../17-auditoria.md) · [Código](../codigo/auditoria.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/auditoria.py
```

Salida observada:
```text
{"actor": "ana", "correlacion": 1, "operacion": "leer", "resultado": "PASA", "tenant": "A"}
```

JSON fija campos; no es log persistido ni evidencia de commit.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import auditoria as m; from modelo import preparar; import json; r=json.loads(m.evento('"'"'ana'"'"','"'"'firmar'"'"','"'"'PASA'"'"',2)); assert set(r)=={'"'"'actor'"'"','"'"'tenant'"'"','"'"'operacion'"'"','"'"'resultado'"'"','"'"'correlacion'"'"'} and r['"'"'tenant'"'"']=='"'"'A'"'"'; print('"'"'evento mínimo'"'"')'
```

Salida: `evento mínimo`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Auditoria -q
```

Resultado observado: 4 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Prueba un resultado no admitido; añade al diseño (no al fixture) timestamp y referencia protegida.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
