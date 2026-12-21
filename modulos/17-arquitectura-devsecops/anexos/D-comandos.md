# Anexo D — Catálogo de comandos ejecutados

[Índice](../README.md)

Ejecutar desde la raíz del módulo con Python 3.12.16. No instalar paquetes. Los comandos operan sobre fixtures y código propio; HTTP y su regresión crean únicamente un servidor propio efímero en loopback. No apuntar a otros destinos. La opción -B evita escribir bytecode; no es sandbox. Los filtros de unittest deben reportar al menos una prueba. Salidas largas: extracto inicial.

## Demostraciones originales

| N.º | Comando | Observación de ejecución | Finalidad |
|---:|---|---|---|
| 1 | `python3 -B codigo/artefacto.py` | `{'sha256': '0fd44e625e3b6773eaef11ac1ee5c0fee8c416af7122cea5355a6bdbe6c01163', 'bytes': 1049, 'repetible': True, 'manifiesto': True}` | Ejecutar artefacto; contrastar con laboratorio asociado |
| 2 | `python3 -B codigo/cicd.py` | `{'base': [], 'variante': ['verify:permisos']}` | Ejecutar cicd; contrastar con laboratorio asociado |
| 3 | `python3 -B codigo/config.py` | `{'base': [], 'variante': ['uid', 'publicacion']}` | Ejecutar config; contrastar con laboratorio asociado |
| 4 | `python3 -B codigo/contexto.py` | `{'valido': True, 'otro': True, 'ausente': True}` | Ejecutar contexto; contrastar con laboratorio asociado |
| 5 | `python3 -B codigo/datos.py` | `{'vista': ('id', 'estado', 'titulo'), 'audit': ('id', 'estado'), 'otro': ()}` | Ejecutar datos; contrastar con laboratorio asociado |
| 6 | `python3 -B codigo/despliegue.py` | `['CANDIDATO_CONTINUAR', 'REVISAR_REVERSIÓN', 'MUESTRA_INSUFICIENTE']` | Ejecutar despliegue; contrastar con laboratorio asociado |
| 7 | `python3 -B codigo/dfd.py` | `{'nodos': 11, 'flujos': 10, 'cruces': ('F01', 'F02', 'F04', 'F05', 'F06', 'F07', 'F08', 'F09', 'F10')}` | Ejecutar dfd; contrastar con laboratorio asociado |
| 8 | `python3 -B codigo/gate.py` | `['REVISION_HUMANA', 'ARTEFACTO_DISTINTO']` | Ejecutar gate; contrastar con laboratorio asociado |
| 9 | `python3 -B codigo/http_local.py` | `[ { "ruta": "/salud", "status": 200, "datos": { "estado": "ok" }, "tipo": "application/json", "cache": "no-store", "nosniff": "nosniff", "csp": "default-src 'none'; frame-ancestors 'non… (extracto)` | Ejecutar http_local; contrastar con laboratorio asociado |
| 10 | `python3 -B codigo/integrador.py` | `{ "revision": "47670507d10af95314f3de043d1c9c65ca7afe408baac1da7230deb674d81bb1", "artefacto": "0fd44e625e3b6773eaef11ac1ee5c0fee8c416af7122cea5355a6bdbe6c01163", "cruces": 9, "trazabil… (extracto)` | Ejecutar integrador; contrastar con laboratorio asociado |
| 11 | `python3 -B codigo/origen.py` | `{'igual': True, 'permitido': {'Access-Control-Allow-Origin': 'https://app.lab.test', 'Vary': 'Origin'}, 'otro': None}` | Ejecutar origen; contrastar con laboratorio asociado |
| 12 | `python3 -B codigo/procedencia.py` | `{'coincide': True, 'otro': False, 'autenticada': False}` | Ejecutar procedencia; contrastar con laboratorio asociado |
| 13 | `python3 -B codigo/proxy.py` | `{'edge': 'https://app.lab.test/portal/inicio', 'directo': None}` | Ejecutar proxy; contrastar con laboratorio asociado |
| 14 | `python3 -B codigo/proyeccion.py` | `{'publico': {'id': 'D-1', 'estado': 'aprobado'}, 'vista': {'id': 'D-1', 'estado': 'aprobado', 'titulo': 'Informe A'}, 'desconocido': None}` | Ejecutar proyeccion; contrastar con laboratorio asociado |
| 15 | `python3 -B codigo/riesgo.py` | `[{'inicial': 'CRITICO', 'residual': 'MEDIO'}, {'inicial': 'CRITICO', 'residual': 'NO_VERIFICADO'}]` | Ejecutar riesgo; contrastar con laboratorio asociado |
| 16 | `python3 -B codigo/sast.py` | `{'fuente': [], 'control': [{'regla': 'LLAMADA', 'linea': 1}]}` | Ejecutar sast; contrastar con laboratorio asociado |
| 17 | `python3 -B codigo/sbom.py` | `{'componentes': 2, 'integridad': True}` | Ejecutar sbom; contrastar con laboratorio asociado |
| 18 | `python3 -B codigo/sca.py` | `{'estado': 'SIN_COINCIDENCIAS_EN_FIXTURE', 'hallazgos': []}` | Ejecutar sca; contrastar con laboratorio asociado |
| 19 | `python3 -B codigo/segmentos.py` | `{'web_api': True, 'browser_db': False, 'reversa': False, 'auditoria': {'faltantes': [], 'sobrantes': []}}` | Ejecutar segmentos; contrastar con laboratorio asociado |
| 20 | `python3 -B codigo/stride.py` | `{'S': 1, 'T': 2, 'R': 2, 'I': 2, 'D': 1, 'E': 2}` | Ejecutar stride; contrastar con laboratorio asociado |
| 21 | `python3 -B codigo/trazabilidad.py` | `{'requisitos': 10, 'con_prueba': 10, 'pasa': 1}` | Ejecutar trazabilidad; contrastar con laboratorio asociado |

## Regresión por clase

| N.º | Comando | Observación de ejecución | Finalidad |
|---:|---|---|---|
| 22 | `python3 -B -m unittest discover -s tests -k DFD -q` | `8 métodos · OK` | Regresión DFD; exigir al menos un caso |
| 23 | `python3 -B -m unittest discover -s tests -k Datos -q` | `8 métodos · OK` | Regresión Datos; exigir al menos un caso |
| 24 | `python3 -B -m unittest discover -s tests -k STRIDE -q` | `6 métodos · OK` | Regresión STRIDE; exigir al menos un caso |
| 25 | `python3 -B -m unittest discover -s tests -k Riesgo -q` | `6 métodos · OK` | Regresión Riesgo; exigir al menos un caso |
| 26 | `python3 -B -m unittest discover -s tests -k Trazabilidad -q` | `6 métodos · OK` | Regresión Trazabilidad; exigir al menos un caso |
| 27 | `python3 -B -m unittest discover -s tests -k Origen -q` | `16 métodos · OK` | Regresión Origen; exigir al menos un caso |
| 28 | `python3 -B -m unittest discover -s tests -k Proxy -q` | `6 métodos · OK` | Regresión Proxy; exigir al menos un caso |
| 29 | `python3 -B -m unittest discover -s tests -k Proyeccion -q` | `6 métodos · OK` | Regresión Proyeccion; exigir al menos un caso |
| 30 | `python3 -B -m unittest discover -s tests -k Contexto -q` | `9 métodos · OK` | Regresión Contexto; exigir al menos un caso |
| 31 | `python3 -B -m unittest discover -s tests -k Segmentos -q` | `7 métodos · OK` | Regresión Segmentos; exigir al menos un caso |
| 32 | `python3 -B -m unittest discover -s tests -k HTTP -q` | `10 métodos · OK` | Regresión HTTP; exigir al menos un caso |
| 33 | `python3 -B -m unittest discover -s tests -k Config -q` | `11 métodos · OK` | Regresión Config; exigir al menos un caso |
| 34 | `python3 -B -m unittest discover -s tests -k SAST -q` | `8 métodos · OK` | Regresión SAST; exigir al menos un caso |
| 35 | `python3 -B -m unittest discover -s tests -k SCA -q` | `7 métodos · OK` | Regresión SCA; exigir al menos un caso |
| 36 | `python3 -B -m unittest discover -s tests -k SBOM -q` | `7 métodos · OK` | Regresión SBOM; exigir al menos un caso |
| 37 | `python3 -B -m unittest discover -s tests -k Artefacto -q` | `10 métodos · OK` | Regresión Artefacto; exigir al menos un caso |
| 38 | `python3 -B -m unittest discover -s tests -k Procedencia -q` | `6 métodos · OK` | Regresión Procedencia; exigir al menos un caso |
| 39 | `python3 -B -m unittest discover -s tests -k CICD -q` | `7 métodos · OK` | Regresión CICD; exigir al menos un caso |
| 40 | `python3 -B -m unittest discover -s tests -k Gate -q` | `9 métodos · OK` | Regresión Gate; exigir al menos un caso |
| 41 | `python3 -B -m unittest discover -s tests -k Despliegue -q` | `9 métodos · OK` | Regresión Despliegue; exigir al menos un caso |
| 42 | `python3 -B -m unittest discover -s tests -k Integrador -q` | `7 métodos · OK` | Regresión Integrador; exigir al menos un caso |
| 43 | `python3 -B -m unittest discover -s tests -k Instantaneas -q` | `6 métodos · OK` | Regresión Instantaneas; exigir al menos un caso |

## Contratos dirigidos

| N.º | Comando | Observación de ejecución | Finalidad |
|---:|---|---|---|
| 44 | `python3 -B -m unittest discover -s tests -k test_matriz -q` | `1 métodos · OK` | Casos que coinciden con test_matriz; revisar aserciones |
| 45 | `python3 -B -m unittest discover -s tests -k test_cruces -q` | `1 métodos · OK` | Casos que coinciden con test_cruces; revisar aserciones |
| 46 | `python3 -B -m unittest discover -s tests -k test_nodo_duplicado -q` | `1 métodos · OK` | Casos que coinciden con test_nodo_duplicado; revisar aserciones |
| 47 | `python3 -B -m unittest discover -s tests -k test_otro_tenant -q` | `2 métodos · OK` | Casos que coinciden con test_otro_tenant; revisar aserciones |
| 48 | `python3 -B -m unittest discover -s tests -k test_credenciales -q` | `1 métodos · OK` | Casos que coinciden con test_credenciales; revisar aserciones |
| 49 | `python3 -B -m unittest discover -s tests -k test_directo -q` | `1 métodos · OK` | Casos que coinciden con test_directo; revisar aserciones |
| 50 | `python3 -B -m unittest discover -s tests -k test_origen_otro -q` | `1 métodos · OK` | Casos que coinciden con test_origen_otro; revisar aserciones |
| 51 | `python3 -B -m unittest discover -s tests -k test_csp -q` | `1 métodos · OK` | Casos que coinciden con test_csp; revisar aserciones |
| 52 | `python3 -B -m unittest discover -s tests -k test_no_autenticada -q` | `1 métodos · OK` | Casos que coinciden con test_no_autenticada; revisar aserciones |
| 53 | `python3 -B -m unittest discover -s tests -k test_archivo_diferente -q` | `1 métodos · OK` | Casos que coinciden con test_archivo_diferente; revisar aserciones |
| 54 | `python3 -B -m unittest discover -s tests -k test_artefacto_distinto -q` | `1 métodos · OK` | Casos que coinciden con test_artefacto_distinto; revisar aserciones |
| 55 | `python3 -B -m unittest discover -s tests -k test_pin_forma -q` | `1 métodos · OK` | Casos que coinciden con test_pin_forma; revisar aserciones |
| 56 | `python3 -B -m unittest discover -s tests -k test_denominador -q` | `1 métodos · OK` | Casos que coinciden con test_denominador; revisar aserciones |
| 57 | `python3 -B -m unittest discover -s tests -k test_build -q` | `2 métodos · OK` | Casos que coinciden con test_build; revisar aserciones |
| 58 | `python3 -B -m unittest discover -s tests -k test_gate -q` | `1 métodos · OK` | Casos que coinciden con test_gate; revisar aserciones |
| 59 | `python3 -B -m unittest discover -s tests -k test_latencia -q` | `1 métodos · OK` | Casos que coinciden con test_latencia; revisar aserciones |
| 60 | `python3 -B -m unittest discover -s tests -k test_integridad -q` | `1 métodos · OK` | Casos que coinciden con test_integridad; revisar aserciones |
| 61 | `python3 -B -m unittest discover -s tests -k test_determinismo -q` | `1 métodos · OK` | Casos que coinciden con test_determinismo; revisar aserciones |

## Entorno y fixtures

| N.º | Comando | Observación de ejecución | Finalidad |
|---:|---|---|---|
| 62 | `python3 --version` | `Python 3.12.16` | Intérprete usado |
| 63 | `python3 -B -c 'import sys; print(sys.implementation.name)'` | `cpython` | Implementación del intérprete |
| 64 | `python3 -B -m unittest discover -s tests -q` | `175 métodos · OK` | Regresión completa |
| 65 | `python3 -B -c 'from pathlib import Path; import ast; p=list(Path('"'"'codigo'"'"').glob('"'"'*.py'"'"')); [ast.parse(x.read_text()) for x in p]; print(len(p))'` | `21` | Parseo AST de todos los programas propios |
| 66 | `python3 -B -c 'from pathlib import Path; import csv; print(len(list(csv.DictReader(Path('"'"'fixtures/amenazas.csv'"'"').open()))))'` | `10` | Hipótesis del registro CSV |
| 67 | `python3 -B -c 'from pathlib import Path; print(len(list(Path('"'"'laboratorios'"'"').glob('"'"'*.md'"'"'))))'` | `21` | Laboratorios de aula |
| 68 | `python3 -B -c 'from pathlib import Path; print(len(list(Path('"'"'codigo'"'"').glob('"'"'*.py'"'"'))))'` | `21` | Programas de aula |
| 69 | `python3 -B -c 'from pathlib import Path; import hashlib; print(hashlib.sha256(Path('"'"'fixtures/arquitectura.json'"'"').read_bytes()).hexdigest())'` | `700e0393c43330280b426f6606735aa2b38e25ae38e6c51b3487f9f90e996ef9` | Hash de bytes del fixture DFD |
| 70 | `python3 -B -m json.tool fixtures/arquitectura.json` | `{ "flujos": [ { "canal": "https", "dato": "solicitud", "destino": "edge", "id": "F01", "origen": "browser" }, { "canal": "https", "dato": "solicitud", "destino": "web", "id": "F02", "or… (extracto)` | Validez sintáctica de arquitectura.json; no demuestra seguridad |
| 71 | `python3 -B -m json.tool fixtures/config_declarativa.json` | `{ "cap_drop": [ "ALL" ], "healthcheck": true, "imagen": "lab-app@sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "privilegiado": false, "publicaciones": [], "r… (extracto)` | Validez sintáctica de config_declarativa.json; no demuestra seguridad |
| 72 | `python3 -B -m json.tool fixtures/lock_avisos.json` | `{ "avisos": [ { "afectadas": [ "1.1.0" ], "id": "LAB-001", "paquete": "lab-util", "severidad": "ALTA" }, { "afectadas": [ "1.9.0" ], "id": "LAB-002", "paquete": "lab-parser", "severidad… (extracto)` | Validez sintáctica de lock_avisos.json; no demuestra seguridad |
| 73 | `python3 -B -m json.tool fixtures/plan_ci.json` | `{ "build": { "acciones": [], "confianza": "revisada", "deps": [ "verify" ], "permisos": [ "contents:read" ] }, "gate": { "acciones": [], "confianza": "revisada", "deps": [ "build" ], "p… (extracto)` | Validez sintáctica de plan_ci.json; no demuestra seguridad |
| 74 | `python3 -B -m json.tool fixtures/referencia_build.json` | `{ "bytes": 1049, "declaracion": { "builder": "builder-lab-v1", "fuentes": "47670507d10af95314f3de043d1c9c65ca7afe408baac1da7230deb674d81bb1", "materiales": { "README.txt": "35c0d791e3e3… (extracto)` | Validez sintáctica de referencia_build.json; no demuestra seguridad |

## Oráculos de diseño y construcción

| N.º | Comando | Observación de ejecución | Finalidad |
|---:|---|---|---|
| 75 | `PYTHONPATH=codigo python3 -B -c 'from dfd import *; print(len(NODOS),len(FLUJOS),len(cruces(NODOS,FLUJOS)))'` | `11 10 9` | Nodos, flujos, cruces |
| 76 | `PYTHONPATH=codigo python3 -B -c 'from dfd import *; print(validar(NODOS,FLUJOS))'` | `[]` | Consistencia de estructura |
| 77 | `PYTHONPATH=codigo python3 -B -c 'from dfd import *; print(cruces(NODOS,FLUJOS))'` | `('F01', 'F02', 'F04', 'F05', 'F06', 'F07', 'F08', 'F09', 'F10')` | Flujos a revisar |
| 78 | `PYTHONPATH=codigo python3 -B -c 'from stride import *; print(len(AMENAZAS))'` | `10` | Hipótesis registradas |
| 79 | `PYTHONPATH=codigo python3 -B -c 'from stride import *; print(revisar(AMENAZAS))'` | `[]` | Consistencia de hipótesis |
| 80 | `PYTHONPATH=codigo python3 -B -c 'from riesgo import *; print(nivel(Valor(3,None)))'` | `INCIERTO` | Incertidumbre explícita |
| 81 | `PYTHONPATH=codigo python3 -B -c 'from riesgo import *; print(residual(Valor(3,3),Valor(3,1),'"'"'BLOQUEADO'"'"'))'` | `{'inicial': 'CRITICO', 'residual': 'NO_VERIFICADO'}` | Sin evidencia no hay residual validado |
| 82 | `PYTHONPATH=codigo python3 -B -c 'from datos import *; print(seleccionar(CAMPOS,'"'"'vista'"'"','"'"'restringido'"'"','"'"'A'"'"','"'"'B'"'"'))'` | `()` | Selección sin cruce tenant |
| 83 | `PYTHONPATH=codigo python3 -B -c 'from origen import *; print(cors('"'"'https://otro.lab.test'"'"','"'"'GET'"'"'))'` | `None` | Origen ajeno |
| 84 | `PYTHONPATH=codigo python3 -B -c 'from proxy import *; print(contexto(EDGE))'` | `{'scheme': 'https', 'host': 'app.lab.test', 'root_path': '/portal'}` | Contexto admitido de fixture |
| 85 | `PYTHONPATH=codigo python3 -B -c 'from proyeccion import *; print(proyectar(REGISTRO,'"'"'publico'"'"'))'` | `{'id': 'D-1', 'estado': 'aprobado'}` | DTO mínimo |
| 86 | `PYTHONPATH=codigo python3 -B -c 'from contexto import *; print(crear('"'"'AUTOR-A'"'"','"'"'A'"'"','"'"'D-2'"'"','"'"'resumir'"'"'))'` | `None` | Rechazo de recurso fuera del ámbito |
| 87 | `PYTHONPATH=codigo python3 -B -c 'from segmentos import *; print(auditar(REGLAS))'` | `{'faltantes': [], 'sobrantes': []}` | Matriz declarativa |
| 88 | `PYTHONPATH=codigo python3 -B -c 'from config import *; print(revisar(BASE))'` | `[]` | Baseline declarada |
| 89 | `PYTHONPATH=codigo python3 -B -c 'from sast import *; print(analizar(FUENTE))'` | `[]` | Reglas AST limitadas |
| 90 | `PYTHONPATH=codigo python3 -B -c 'from sca import *; print(comparar(LOCK,AVISOS,True))'` | `{'estado': 'SIN_COINCIDENCIAS_EN_FIXTURE', 'hallazgos': []}` | Coincidencias del catálogo sintético |
| 91 | `PYTHONPATH=codigo python3 -B -c 'from sbom import *; from sca import LOCK; print(conciliar(construir(LOCK,GRAFO),LOCK,GRAFO))'` | `True` | Consistencia de inventario sintético |
| 92 | `PYTHONPATH=codigo python3 -B -c 'from artefacto import *; print(sha(construir_zip(fuentes())))'` | `0fd44e625e3b6773eaef11ac1ee5c0fee8c416af7122cea5355a6bdbe6c01163` | Identidad SHA256 del candidato |
| 93 | `PYTHONPATH=codigo python3 -B -c 'from artefacto import *; print(len(construir_zip(fuentes())))'` | `1049` | Bytes exactos del ZIP |
| 94 | `PYTHONPATH=codigo python3 -B -c 'from artefacto import *; print(sorted(manifiesto(fuentes())))'` | `['README.txt', 'app.py', 'deps.json', 'sbom.json']` | Nombres fijados |
| 95 | `PYTHONPATH=codigo python3 -B -c 'from artefacto import *; print(construir_zip(fuentes())==construir_zip(fuentes()))'` | `True` | Repetición local |
| 96 | `PYTHONPATH=codigo python3 -B -c 'from procedencia import *; print(ejemplo())'` | `{'coincide': True, 'otro': False, 'autenticada': False}` | Consistencia, no autenticidad |
| 97 | `PYTHONPATH=codigo python3 -B -c 'from cicd import *; print(revisar(PLAN))'` | `[]` | Plan de pipeline |
| 98 | `PYTHONPATH=codigo python3 -B -c 'from despliegue import *; print(ejemplo())'` | `['CANDIDATO_CONTINUAR', 'REVISAR_REVERSIÓN', 'MUESTRA_INSUFICIENTE']` | Tres decisiones sintéticas |
| 99 | `PYTHONPATH=codigo python3 -B -c 'from integrador import *; print(ejecutar()['"'"'trazabilidad'"'"'])'` | `{'requisitos': 10, 'con_prueba': 10, 'pasa': 5, 'filas': [('R01', 'P01', 'NO_EJECUTADO'), ('R02', 'P02', 'PASA'), ('R03', 'P03', 'NO_EJECUTADO'), ('R04', 'P04', 'BLOQUEADO'), ('R05', 'P… (extracto)` | Denominador de requisitos |
| 100 | `PYTHONPATH=codigo python3 -B -c 'from integrador import *; print(ejecutar()['"'"'gate'"'"'])'` | `PENDIENTE` | Compuerta pendiente |
| 101 | `PYTHONPATH=codigo python3 -B -c 'from integrador import *; print(ejecutar()['"'"'candidato_distinto'"'"'])'` | `ARTEFACTO_DISTINTO` | No promover artefacto diferente |
| 102 | `PYTHONPATH=codigo python3 -B -c 'from integrador import *; print(ejecutar()['"'"'revision'"'"'])'` | `47670507d10af95314f3de043d1c9c65ca7afe408baac1da7230deb674d81bb1` | Identidad de manifiesto |

**Total: 102 comandos distintos ejecutados con código de salida 0.** No son 102 controles independientes: varios son vistas del mismo modelo. Los resultados HTTP sólo prueban el contrato local y sus casos negativos definidos.
