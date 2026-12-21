# Anexo D — Catálogo de comandos reproducibles

[Índice](../README.md)

Ejecutados desde la raíz del módulo en Linux con Bash y Python 3.12.16, SQLite 3.55.0. Solo lectura de archivos de aula, prácticas en memoria y consultas de versión; sin red ni cambios externos. `PYTHONPATH=codigo` se aplica al proceso de ejemplo. No usar SUDO. El marcador [OK] en pruebas indica que hubo métodos ejecutados y pasaron; se registra el número, no duración variable. Los outputs largos se resumen; los completos quedan en laboratorios o se reproducen con el comando.

## Programas de aula (ejecución offline)

| Comando | Finalidad | Retorno observado |
|---|---|---|
| `python3 -B codigo/alcance.py` | Demostración alcance; observar salida y contrato | `{'en_ventana': True, 'fin_exclusivo': False, 'revision_distinta': False}` |
| `python3 -B codigo/app.py` | Demostración app; observar salida y contrato | `0, salida completa reproducible` |
| `python3 -B codigo/auditoria.py` | Demostración auditoria; observar salida y contrato | `{"accion":"leer","actor":"ANA","correlacion":"C-1","resultado":"denegado","tenant":"A","version":0}` |
| `python3 -B codigo/cache_control.py` | Demostración cache_control; observar salida y contrato | `{'propio': 'Informe A', 'otro_tenant': None, 'nueva_version': None, 'invalidado': 1}` |
| `python3 -B codigo/cambio.py` | Demostración cambio; observar salida y contrato | `['CANDIDATO_A_APROBACION', 'DETENER', 'ARTEFACTO_DISTINTO']` |
| `python3 -B codigo/cobertura.py` | Demostración cobertura; observar salida y contrato | `0, salida completa reproducible` |
| `python3 -B codigo/contratos.py` | Demostración contratos; observar salida y contrato | `0, salida completa reproducible` |
| `python3 -B codigo/cuotas.py` | Demostración cuotas; observar salida y contrato | `[(True, 1), (False, 1), (True, 1), (True, 1)]` |
| `python3 -B codigo/entrada.py` | Demostración entrada; observar salida y contrato | `{'id': 'D-1', 'titulo': 'Informe de gestión', 'version': 1}` |
| `python3 -B codigo/evidencia.py` | Demostración evidencia; observar salida y contrato | `{'digest': '911b8f346616ebdb6c1581f796871b4e5b047a4acf2ac0c0270f8e7beef62635', 'valido': True, 'alterado': False}` |
| `python3 -B codigo/expediente.py` | Demostración expediente; observar salida y contrato | `0, salida completa reproducible` |
| `python3 -B codigo/flujo.py` | Demostración flujo; observar salida y contrato | `{'vigente': (200, 'aprobado'), 'desactualizada': (409, None)}` |
| `python3 -B codigo/idempotencia.py` | Demostración idempotencia; observar salida y contrato | `[('REPETIR', (200, 2)), ('NUEVO', None), ('CONFLICTO', None)]` |
| `python3 -B codigo/integrador.py` | Demostración integrador; observar salida y contrato | `0, salida completa reproducible` |
| `python3 -B codigo/permisos.py` | Demostración permisos; observar salida y contrato | `{'ANA': False, 'BETO': True, 'CLARA': False, 'DANI': False, 'ELI': False}` |
| `python3 -B codigo/repositorio.py` | Demostración repositorio; observar salida y contrato | `{'A': 'Informe A', 'B': 'Informe B', 'ausente': None}` |
| `python3 -B codigo/restauracion.py` | Demostración restauracion; observar salida y contrato | `{'integridad': True, 'copia_conserva': True, 'difiere_origen': True, 'aislamiento': True}` |
| `python3 -B codigo/retest.py` | Demostración retest; observar salida y contrato | `{"['PASA']": 'DEMOSTRACION', "['FALLA']": 'REGRESION', "['BLOQUEADO']": 'PENDIENTE', '[]': 'PENDIENTE'}` |

## Regresión por componente

| Comando | Finalidad | Retorno observado |
|---|---|---|
| `python3 -B -m unittest discover -s tests -k Alcance -q` | Pruebas de Alcance | `9 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Contratos -q` | Pruebas de Contratos | `6 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Cobertura -q` | Pruebas de Cobertura | `7 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Entrada -q` | Pruebas de Entrada | `17 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Permisos -q` | Pruebas de Permisos | `6 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Flujo -q` | Pruebas de Flujo | `5 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Auditoria -q` | Pruebas de Auditoria | `5 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Repositorio -q` | Pruebas de Repositorio | `7 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Aplicacion -q` | Pruebas de Aplicacion | `15 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Idempotencia -q` | Pruebas de Idempotencia | `8 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Cache -q` | Pruebas de Cache | `8 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Cuotas -q` | Pruebas de Cuotas | `7 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Restauracion -q` | Pruebas de Restauracion | `3 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Evidencia -q` | Pruebas de Evidencia | `6 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Retest -q` | Pruebas de Retest | `8 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Cambio -q` | Pruebas de Cambio | `6 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Integrador -q` | Pruebas de Integrador | `3 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k Expediente -q` | Pruebas de Expediente | `4 métodos, OK` |

## Pruebas dirigidas

| Comando | Finalidad | Retorno observado |
|---|---|---|
| `python3 -B -m unittest discover -s tests -k test_matriz -q` | 80 celdas de política bajo un método | `1 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k test_fk -q` | FK compuesta | `1 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k test_cas -q` | Predicado de actualización | `1 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k test_b_no_cambia -q` | Aislamiento de fila | `1 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k test_fallo_rollback -q` | Atomicidad ante excepción | `1 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k test_evento_exito -q` | Evento confirmado | `1 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k test_denegacion_estado -q` | Denegación sin modificaciones | `1 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k test_version_tipo -q` | Versión estricta | `1 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k test_revocacion -q` | Autorización fresca | `2 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k test_copia_independiente -q` | Independencia de copia | `1 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k test_baseline_simulada -q` | Procedencia de la baseline | `1 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k test_compuerta_pendiente -q` | No libera | `1 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k test_repetible -q` | Determinismo del integrador | `1 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k test_manifest -q` | Verificación de manifiesto | `1 métodos, OK` |
| `python3 -B -m unittest discover -s tests -k test_surrogate -q` | Entrada Unicode no válida | `1 métodos, OK` |

## Entorno, formato e inspección local

| Comando | Finalidad | Retorno observado |
|---|---|---|
| `python3 --version` | Versión de intérprete | `Python 3.12.16` |
| `python3 -B -c 'import sqlite3; print(sqlite3.sqlite_version)'` | Versión motor SQLite | `3.55.0` |
| `python3 -B -c 'import sys; print(sys.implementation.name)'` | Implementación de Python | `cpython` |
| `python3 -B -c 'import unicodedata; print(unicodedata.unidata_version)'` | Versión de base Unicode | `15.0.0` |
| `python3 -B -m json.tool fixtures/baseline_simulado.json` | Validación sintáctica fixture | `0, salida completa reproducible` |
| `python3 -B -m unittest discover -s tests -q` | Suite completa | `130 métodos, OK` |
| `python3 -B -c 'from pathlib import Path; import ast; p=list(Path("codigo").glob("*.py")); [ast.parse(x.read_text()) for x in p]; print(len(p))'` | Parseo sintáctico sin escribir bytecode | `18` |
| `python3 -B -c 'import sqlite3; c=sqlite3.connect(":memory:"); print(c.execute("SELECT sqlite_version()").fetchone()[0]); c.close()'` | Consulta SQL local en memoria | `3.55.0` |
| `python3 -B -c 'import json; from pathlib import Path; f=json.loads(Path("fixtures/baseline_simulado.json").read_text()); print(f["procedencia"])'` | Verificar etiqueta sintética | `simulado` |
| `python3 -B -c 'import json; from pathlib import Path; f=json.loads(Path("fixtures/baseline_simulado.json").read_text()); print(len(f["casos"]))'` | Contar casos históricos simulados | `3` |
| `python3 -B -c 'import hashlib; from pathlib import Path; print(hashlib.sha256(Path("fixtures/baseline_simulado.json").read_bytes()).hexdigest())'` | Identidad de bytes del fixture | `bcb7dfb90d1cd271ba66cf040f52f9094acec123da129cce4a7168c5bb69481e` |
| `python3 -B -c 'from pathlib import Path; print(len(list(Path("laboratorios").glob("*.md"))))'` | Inventario de laboratorios propios | `18` |
| `python3 -B -c 'from pathlib import Path; print(len(list(Path("codigo").glob("*.py"))))'` | Inventario de programas propios | `18` |
| `python3 -B -c 'from pathlib import Path; print(len(list(Path("tests").glob("test*.py"))))'` | Inventario de archivos de pruebas | `1` |

## Consultas de resultados y verificaciones específicas

| Comando | Finalidad | Retorno observado |
|---|---|---|
| `PYTHONPATH=codigo python3 -B -c 'from cobertura import ejemplo; print(ejemplo()['"'"'cobertura'"'"'])'` | Denominador de ejecución | `0.6` |
| `PYTHONPATH=codigo python3 -B -c 'from permisos import ejemplo; print(ejemplo())'` | Decisiones por rol | `{'ANA': False, 'BETO': True, 'CLARA': False, 'DANI': False, 'ELI': False}` |
| `PYTHONPATH=codigo python3 -B -c 'from repositorio import preparar; c=preparar(); print(c.execute('"'"'PRAGMA foreign_keys'"'"').fetchone()); c.close()'` | FK habilitada en la conexión propia | `(1,)` |
| `PYTHONPATH=codigo python3 -B -c 'from repositorio import preparar; c=preparar(); print(c.execute('"'"'PRAGMA integrity_check'"'"').fetchone()); c.close()'` | Integridad de SQLite de aula | `('ok',)` |
| `PYTHONPATH=codigo python3 -B -c 'from repositorio import preparar; c=preparar(); print(c.execute('"'"'PRAGMA foreign_key_check'"'"').fetchall()); c.close()'` | Infracciones FK del fixture | `[]` |
| `PYTHONPATH=codigo python3 -B -c 'from repositorio import preparar; c=preparar(); print(c.execute('"'"'SELECT tenant,COUNT(*) FROM documento GROUP BY tenant ORDER BY tenant'"'"').fetchall()); c.close()'` | Recuento por ámbito de aula | `[('A', 1), ('B', 2)]` |
| `PYTHONPATH=codigo python3 -B -c 'from repositorio import preparar; c=preparar(); print(c.execute('"'"'SELECT tenant,id,estado,version FROM documento ORDER BY tenant,id'"'"').fetchall()); c.close()'` | Estado inicial | `[('A', 'D-1', 'borrador', 1), ('B', 'D-1', 'aprobado', 1), ('B', 'D-2', 'borrador', 1)]` |
| `PYTHONPATH=codigo python3 -B -c 'from entrada import texto; print(texto('"'"'Cafe\u0301'"'"'))'` | Normalización canónica | `Café` |
| `PYTHONPATH=codigo python3 -B -c 'from entrada import texto; print(len(texto('"'"'a'"'"'*80)))'` | Frontera de título | `80` |
| `PYTHONPATH=codigo python3 -B -c 'from cuotas import ejemplo; print(ejemplo())'` | Saldo y periodo lógico | `[(True, 1), (False, 1), (True, 1), (True, 1)]` |
| `PYTHONPATH=codigo python3 -B -c 'from auditoria import ejemplo; import json; print(sorted(json.loads(ejemplo())))'` | Campos de evento | `['accion', 'actor', 'correlacion', 'resultado', 'tenant', 'version']` |
| `PYTHONPATH=codigo python3 -B -c 'from restauracion import ejemplo; print(ejemplo()['"'"'integridad'"'"'])'` | Verificación del respaldo | `True` |
| `PYTHONPATH=codigo python3 -B -c 'from evidencia import ejemplo; print(ejemplo()['"'"'valido'"'"'])'` | Evidencia intacta | `True` |
| `PYTHONPATH=codigo python3 -B -c 'from evidencia import ejemplo; print(ejemplo()['"'"'alterado'"'"'])'` | Alteración detectada | `False` |
| `PYTHONPATH=codigo python3 -B -c 'from integrador import ejecutar; print(ejecutar()['"'"'resumen'"'"']['"'"'pasa'"'"'])'` | 12 casos aprobados | `12` |
| `PYTHONPATH=codigo python3 -B -c 'from integrador import ejecutar; print(ejecutar()['"'"'resumen'"'"']['"'"'cobertura'"'"'])'` | Cobertura de integración | `1.0` |
| `PYTHONPATH=codigo python3 -B -c 'from integrador import ejecutar; r=ejecutar(); print(next(x['"'"'observacion'"'"'] for x in r['"'"'casos'"'"'] if x['"'"'caso'"'"']=='"'"'C-06'"'"'))'` | Rollback observado | `{'estado': 503, 'cambios': 0, 'eventos': 0, 'campos': ['error'], 'fallos': []}` |
| `PYTHONPATH=codigo python3 -B -c 'from integrador import ejecutar; from evidencia import verificar; r=ejecutar(); print(verificar(r['"'"'casos'"'"'],r['"'"'manifiesto'"'"']))'` | Integridad del manifiesto | `True` |
| `PYTHONPATH=codigo python3 -B -c 'from integrador import ejecutar; print(ejecutar()==ejecutar())'` | Reproducibilidad | `True` |
| `PYTHONPATH=codigo python3 -B -c 'from expediente import construir; print(construir()['"'"'controles'"'"'])'` | Controles antes de liberar | `{'retest': 'PENDIENTE', 'regresion': 'PASA', 'restore': 'NO_EJECUTADO', 'revision': 'BLOQUEADO', 'monitoreo': 'NO_EJECUTADO'}` |
| `PYTHONPATH=codigo python3 -B -c 'from expediente import construir; print(construir()['"'"'decision'"'"'])'` | Gate pendiente | `PENDIENTE` |
| `PYTHONPATH=codigo python3 -B -c 'from expediente import construir; print([x['"'"'estado'"'"'] for x in construir()['"'"'comparaciones'"'"']])'` | Procedencia de comparaciones | `['DEMOSTRACION', 'DEMOSTRACION', 'DEMOSTRACION']` |

**87 entradas ejecutadas individualmente, retorno cero.** Varios comandos observan la misma práctica con diferente propósito (demostración, filtro, estado o evidencia); no son 87 controles independientes.
