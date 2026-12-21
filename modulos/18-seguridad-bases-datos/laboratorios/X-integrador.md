# Laboratorio X — Proyecto integrador: seguridad de datos de un SaaS multitenant

[Índice](../README.md) · [Teoría](../24-integrador.md) · [Código](../codigo/integrador.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/integrador.py
```

Salida observada:
```text
{'controles': {'parametros': 'PASA_LOCAL', 'estructura': 'PASA_LOCAL', 'alcance': 'PASA_LOCAL', 'fk_compuesta': 'PASA_LOCAL', 'firma': 'PASA_LOCAL', 'cas': 'PASA_LOCAL', 'respaldo': 'PASA_LOCAL', 'rag': 'PASA_LOCAL', 'pool_modelo': 'PASA_LOCAL', 'config_modelo': 'PASA_LOCAL', 'rls_postgresql': 'NO_EJECUTADO', 'roles_postgresql': 'NO_EJECUTADO', 'tls_hba': 'NO_EJECUTADO', 'pool_real': 'NO_EJECUTADO', 'pitr': 'NO_EJECUTADO'}, 'locales_pasan': 10, 'total': 15, 'gate': 'PENDIENTE'}
```

Regresión y evidencia de modelo no sustituyen verificación de plataforma.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import integrador as m; from modelo import preparar; r=m.ejecutar(); assert r['"'"'locales_pasan'"'"']==10 and r['"'"'total'"'"']==15 and r['"'"'gate'"'"']=='"'"'PENDIENTE'"'"'; assert r['"'"'controles'"'"']['"'"'rls_postgresql'"'"']=='"'"'NO_EJECUTADO'"'"'; print('"'"'10/15, gate pendiente'"'"')'
```

Salida: `10/15, gate pendiente`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k Integrador -q
```

Resultado observado: 5 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Completa matriz de aceptación, responsable y oráculo para cinco controles pendientes.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
