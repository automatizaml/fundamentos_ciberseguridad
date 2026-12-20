# Anexo D — Catálogo ejecutado: Python, unittest y consultas POSIX

Desde la carpeta del módulo sobre VM propia aislada. Python 3.12.16, Linux x86_64 y SQLite 3.55.0; Bash POSIX, utilidades locales del entorno. No instalar paquetes, no sudo, no scanner, no URL ni datos reales. El bloque de pruebas/HTTP crea solo un servidor propio efímero y SQLite en memoria. Consultas de lectura no cambian el sistema; demos modifican únicamente el fixture efímero. `-B` impide escritura de pyc; no promete que todo el entorno sea inmutable. Fallar un filtro sin pruebas no cuenta como éxito; se confirmó número positivo por filtro. Cada comando se ejecutó. Los resultados rc 0 en tests negativos significan que el rechazo esperado se observó. No repetir pruebas sin verificar precondiciones. Referencias de interfaces R205.

## Demostraciones autónomas

| Comando | Objetivo | Evidencia de ejecución |
|---|---|---|
| `python3 -B codigo/alcance.py` | Decisiones exactas y exclusiones | rc 0 |
| `python3 -B codigo/amenazas.py` | Faltantes de controles declarados | rc 0 |
| `python3 -B codigo/base_datos.py` | SQLite: aislamiento y efectos | rc 0; ('pasa', 'pasa', True, True) |
| `python3 -B codigo/cambios.py` | Revisión esperada y autorización | rc 0; (False, True, 2) |
| `python3 -B codigo/configuracion.py` | Examen de valores tipados | rc 0; {'T1': 'pasa', 'T2': 'falla', 'T3': 'indeterminado'} |
| `python3 -B codigo/evidencia.py` | Integridad de un paquete | rc 0; (True, False, 55) |
| `python3 -B codigo/flujo.py` | Declaración y retest | rc 0; ('cerrado', 3) |
| `python3 -B codigo/http_local.py` | Servidor y cliente propios efímeros (3 peticiones por perfil) | rc 0 |
| `python3 -B codigo/integrador.py` | Evaluación y retest offline | rc 0 |
| `python3 -B codigo/matriz.py` | Cobertura y estados | rc 0 |
| `python3 -B codigo/metricas.py` | Corte y proporción | rc 0 |
| `python3 -B codigo/muestreo.py` | Probabilidad hipergeométrica | rc 0; (45, 0.0462063433620871, ['A2', 'A4']) |
| `python3 -B codigo/oraculos.py` | Observaciones y efectos laterales | rc 0; ['pasa', 'falla', 'indeterminado'] |
| `python3 -B codigo/presupuesto.py` | Guardia de reservas | rc 0; [(True, 'reservada'), (False, 'latencia'), (False, 'latencia')] |
| `python3 -B codigo/prioridad.py` | Prioridad contextual | rc 0; ['P0', 'VALIDAR_URGENTE'] |
| `python3 -B codigo/reporte.py` | JSON y CSV de aula | rc 0 |
| `python3 -B codigo/triage.py` | Señales y tasa base | rc 0 |

## Suite y grupos de pruebas

| Comando | Objetivo | Evidencia de ejecución |
|---|---|---|
| `python3 -B -m unittest discover -s tests -q` | Suite integral; resumen | rc 0; 129 pruebas OK |
| `python3 -B -m unittest discover -s tests -v` | Detalle prueba por prueba | rc 0; 129 pruebas OK |
| `python3 -B -m unittest discover -s tests -f -q` | Detener tras primer fallo (si existe) | rc 0; 129 pruebas OK |
| `python3 -B -m unittest discover -s tests -k AlcanceTest -v` | Aislar conjunto AlcanceTest | rc 0; 12 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CambiosTest -v` | Aislar conjunto CambiosTest | rc 0; 6 pruebas OK |
| `python3 -B -m unittest discover -s tests -k AmenazasTest -v` | Aislar conjunto AmenazasTest | rc 0; 6 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MatrizTest -v` | Aislar conjunto MatrizTest | rc 0; 12 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MuestreoTest -v` | Aislar conjunto MuestreoTest | rc 0; 9 pruebas OK |
| `python3 -B -m unittest discover -s tests -k OraculosTest -v` | Aislar conjunto OraculosTest | rc 0; 10 pruebas OK |
| `python3 -B -m unittest discover -s tests -k PresupuestoTest -v` | Aislar conjunto PresupuestoTest | rc 0; 11 pruebas OK |
| `python3 -B -m unittest discover -s tests -k EvidenciaTest -v` | Aislar conjunto EvidenciaTest | rc 0; 9 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ConfigTest -v` | Aislar conjunto ConfigTest | rc 0; 6 pruebas OK |
| `python3 -B -m unittest discover -s tests -k TriageTest -v` | Aislar conjunto TriageTest | rc 0; 8 pruebas OK |
| `python3 -B -m unittest discover -s tests -k PrioridadTest -v` | Aislar conjunto PrioridadTest | rc 0; 10 pruebas OK |
| `python3 -B -m unittest discover -s tests -k FlujoTest -v` | Aislar conjunto FlujoTest | rc 0; 9 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DBTest -v` | Aislar conjunto DBTest | rc 0; 4 pruebas OK |
| `python3 -B -m unittest discover -s tests -k HTTPTest -v` | Aislar conjunto HTTPTest | rc 0; 2 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MetricasTest -v` | Aislar conjunto MetricasTest | rc 0; 7 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ReporteTest -v` | Aislar conjunto ReporteTest | rc 0; 4 pruebas OK |
| `python3 -B -m unittest discover -s tests -k IntegradorTest -v` | Aislar conjunto IntegradorTest | rc 0; 4 pruebas OK |

## Diagnóstico por caso negativo o propiedad

| Comando | Objetivo | Evidencia de ejecución |
|---|---|---|
| `python3 -B -m unittest discover -s tests -k AlcanceTest.test_exclusion -v` | Caso específico test_exclusion de AlcanceTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k AlcanceTest.test_fin_exclusivo -v` | Caso específico test_fin_exclusivo de AlcanceTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k AlcanceTest.test_suspendido -v` | Caso específico test_suspendido de AlcanceTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CambiosTest.test_stale -v` | Caso específico test_stale de CambiosTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CambiosTest.test_exclusion -v` | Caso específico test_exclusion de CambiosTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k AmenazasTest.test_extremo -v` | Caso específico test_extremo de AmenazasTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MatrizTest.test_stale -v` | Caso específico test_stale de MatrizTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MatrizTest.test_evidencia -v` | Caso específico test_evidencia de MatrizTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MatrizTest.test_na_requiere_plan -v` | Caso específico test_na_requiere_plan de MatrizTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MuestreoTest.test_minimo -v` | Caso específico test_minimo de MuestreoTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MuestreoTest.test_determinista -v` | Caso específico test_determinista de MuestreoTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k OraculosTest.test_lateral -v` | Caso específico test_lateral de OraculosTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k OraculosTest.test_http_503 -v` | Caso específico test_http_503 de OraculosTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k PresupuestoTest.test_concurrencia -v` | Caso específico test_concurrencia de PresupuestoTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k PresupuestoTest.test_latencia -v` | Caso específico test_latencia de PresupuestoTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k PresupuestoTest.test_reloj -v` | Caso específico test_reloj de PresupuestoTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k EvidenciaTest.test_modificado -v` | Caso específico test_modificado de EvidenciaTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k EvidenciaTest.test_faltante -v` | Caso específico test_faltante de EvidenciaTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k EvidenciaTest.test_adicional -v` | Caso específico test_adicional de EvidenciaTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ConfigTest.test_false_int -v` | Caso específico test_false_int de ConfigTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ConfigTest.test_falta -v` | Caso específico test_falta de ConfigTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k TriageTest.test_base_rate -v` | Caso específico test_base_rate de TriageTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k TriageTest.test_build -v` | Caso específico test_build de TriageTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k PrioridadTest.test_epss_vencido -v` | Caso específico test_epss_vencido de PrioridadTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k PrioridadTest.test_candidato -v` | Caso específico test_candidato de PrioridadTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k FlujoTest.test_evaluador -v` | Caso específico test_evaluador de FlujoTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k FlujoTest.test_inconcluso -v` | Caso específico test_inconcluso de FlujoTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k FlujoTest.test_base -v` | Caso específico test_base de FlujoTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DBTest.test_otro_tenant -v` | Caso específico test_otro_tenant de DBTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DBTest.test_clave_compuesta -v` | Caso específico test_clave_compuesta de DBTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k HTTPTest.test_antes -v` | Caso específico test_antes de HTTPTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k HTTPTest.test_despues -v` | Caso específico test_despues de HTTPTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MetricasTest.test_cerrado_futuro -v` | Caso específico test_cerrado_futuro de MetricasTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MetricasTest.test_sin_cerrados -v` | Caso específico test_sin_cerrados de MetricasTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ReporteTest.test_formulas -v` | Caso específico test_formulas de ReporteTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ReporteTest.test_orden -v` | Caso específico test_orden de ReporteTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k IntegradorTest.test_determinismo -v` | Caso específico test_determinismo de IntegradorTest | rc 0; 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k IntegradorTest.test_cierre -v` | Caso específico test_cierre de IntegradorTest | rc 0; 1 pruebas OK |

## Consultas de capacidad, integridad y formato

| Comando | Objetivo | Evidencia de ejecución |
|---|---|---|
| `python3 --version` | Versión del intérprete | rc 0; Python 3.12.16 |
| `uname -s` | Familia SO de referencia | rc 0; Linux |
| `uname -m` | Arquitectura de referencia | rc 0; x86_64 |
| `python3 -B -c 'import sqlite3; print(sqlite3.sqlite_version)'` | SQLite enlazado por Python | rc 0; 3.55.0 |
| `python3 -B -c 'import sys; print(sys.byteorder)'` | Orden de bytes del host | rc 0; little |
| `python3 -B -c 'import platform; print(platform.python_implementation())'` | Implementación Python | rc 0; CPython |
| `python3 -B -c 'import math; print(math.comb(10,3))'` | Combinatoria exacta | rc 0; 120 |
| `python3 -B -c 'from fractions import Fraction; print(Fraction(9,108))'` | Proporción exacta | rc 0; 1/12 |
| `python3 -B -c 'from datetime import datetime,timezone; print(datetime(2026,12,20,tzinfo=timezone.utc).isoformat())'` | Hora fija con zona | rc 0; 2026-12-20T00:00:00+00:00 |
| `python3 -B -c 'import hashlib; print(hashlib.sha256(b"LAB13").hexdigest())'` | Hash de bytes públicos del fixture | rc 0; c89231afa934db7a9fcf5a49750e769129c7e668507dd557beccc1f4f3baa09f |
| `python3 -B -c 'import json; print(json.dumps({"estado":"pasa","build":"B1"},sort_keys=True))'` | Representación JSON ordenada | rc 0; {"build": "B1", "estado": "pasa"} |
| `python3 -B -c 'import ast,pathlib; print(len(ast.parse(pathlib.Path("codigo/alcance.py").read_text()).body))'` | Parsear fuente propia sin ejecutarla | rc 0; 12 |
| `python3 -B -c 'from pathlib import Path; print(len(list(Path("codigo").glob("*.py"))))'` | Contar programas propios | rc 0; 17 |
| `python3 -B -c 'from pathlib import Path; print(len(list(Path("laboratorios").glob("*.md"))))'` | Contar prácticas | rc 0; 17 |
| `python3 -B -c 'from pathlib import Path; import ast; print(sum(isinstance(n,ast.ClassDef) for n in ast.parse(Path("tests/test_metodologia.py").read_text()).body))'` | Contar clases de prueba | rc 0; 17 |
| `python3 -B -c 'from pathlib import Path; import ast; print(sum(isinstance(n,ast.FunctionDef) and n.name.startswith("test_") for n in ast.walk(ast.parse(Path("tests/test_metodologia.py").read_text()))))'` | Contar métodos de prueba | rc 0; 129 |
| `PYTHONPATH=codigo python3 -B anexos/preparacion.py` | Validar preparación de catálogo; sin salida | rc 0 |
| `PYTHONPATH=codigo python3 -B -c 'from reporte import demo; import json; print(len(json.loads(demo()[0])))'` | Contar registros JSON propios | rc 0; 1 |
| `PYTHONPATH=codigo python3 -B -c 'from reporte import demo; import csv,io; print(len(list(csv.DictReader(io.StringIO(demo()[1])))))'` | Contar registros CSV propios | rc 0; 1 |
| `PYTHONPATH=codigo python3 -B -c 'from reporte import demo; print(demo()[0])' \| python3 -B -m json.tool` | Formatear exclusivamente JSON de aula | rc 0; [ |
| `PYTHONPATH=codigo python3 -B -c 'from integrador import ejecutar; print(ejecutar()["cierre"])'` | Estado de cierre del caso final | rc 0; cerrado |
| `PYTHONPATH=codigo python3 -B -c 'from alcance import ejemplo; print(ejemplo().revision)'` | Versión del alcance de aula | rc 0; 1 |
| `PYTHONPATH=codigo python3 -B -c 'from muestreo import n_minimo; from fractions import Fraction; print(n_minimo(100,5,Fraction(1,20)))'` | Muestra mínima reproducible | rc 0; 45 |
| `PYTHONPATH=codigo python3 -B -c 'from base_datos import demo; print(demo())'` | Repetir snapshot SQLite en memoria | rc 0; ('pasa', 'pasa', True, True) |
| `wc -l codigo/alcance.py` | Tamaño fuente propia en líneas | rc 0; 68 codigo/alcance.py |
| `wc -l tests/test_metodologia.py` | Tamaño de suite en líneas | rc 0; 303 tests/test_metodologia.py |
| `sha256sum codigo/alcance.py` | Digest de fuente propia | rc 0 |
| `sha256sum tests/test_metodologia.py` | Digest de suite propia | rc 0 |
| `grep -n '^class ' tests/test_metodologia.py` | Nombres y ubicación clases de pruebas | rc 0; 29:class AlcanceTest(unittest.TestCase): |
| `grep -n '^def ' codigo/muestreo.py` | Funciones del modelo de muestreo | rc 0; 7:def prob_omitir(N, D, n): |
| `grep -n 'Cache-Control' codigo/http_local.py` | Identificar requisito y oráculo en código propio | rc 0; 35:                self.send_header("Cache-Control", "no-store") |
| `sed -n '1,12p' 01-evaluacion.md` | Consultar encabezado de lección propia | rc 0 |

En Windows/macOS las consultas POSIX pueden requerir adaptación y no se verificaron. No usar un comando fuera de objetivo; no registrar configuración efectiva ni información real en salidas públicas. Para errores de pruebas, usar la receta vinculada y recuperar el fixture en vez de relajar el oráculo.
