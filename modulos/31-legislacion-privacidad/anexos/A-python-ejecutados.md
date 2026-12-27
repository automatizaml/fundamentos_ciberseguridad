# Comandos ejecutados para el módulo 31

Ejecutar desde la carpeta del módulo y solo con sus fixtures. Python 3.10+; en Windows usar `py -3` si corresponde (no verificado). La biblioteca `zoneinfo` requiere base de zonas horarias del sistema o paquete tzdata según plataforma. Sin instalación adicional en entorno local.

| Comando | Evidencia |
|---|---|
| `python3 --version` | versión intérprete (ver registro) |
| `python3 -c 'import sqlite3; print(sqlite3.sqlite_version)'` | versión SQLite (consulta) |
| `python3 -m py_compile codigo/*.py` | sintaxis válida local |
| `python3 codigo/demo.py all` | 151 casos, todos coinciden |
| `python3 -m unittest discover -s tests -v` | 158 pruebas pasan |
| `python3 -m unittest discover -s tests -q` | 158 pruebas pasan |

## Ejecuciones individuales (34 CLI + 34 regresiones filtradas)

| Laboratorio | CLI | Regresión | Casos |
|---|---|---|---:|
| L01-calendario | `python3 codigo/demo.py L01-calendario` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L01_calendario -q` | 4 |
| L02-aplicabilidad | `python3 codigo/demo.py L02-aplicabilidad` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L02_aplicabilidad -q` | 4 |
| L03-clasificacion | `python3 codigo/demo.py L03-clasificacion` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L03_clasificacion -q` | 4 |
| L04-roles | `python3 codigo/demo.py L04-roles` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L04_roles -q` | 4 |
| L05-licitud | `python3 codigo/demo.py L05-licitud` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L05_licitud -q` | 5 |
| L06-consentimiento | `python3 codigo/demo.py L06-consentimiento` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L06_consentimiento -q` | 5 |
| L07-minimizacion | `python3 codigo/demo.py L07-minimizacion` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L07_minimizacion -q` | 4 |
| L08-derechos-plazos | `python3 codigo/demo.py L08-derechos-plazos` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L08_derechos_plazos -q` | 4 |
| L09-exportacion | `python3 codigo/demo.py L09-exportacion` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L09_exportacion -q` | 5 |
| L10-workflow | `python3 codigo/demo.py L10-workflow` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L10_workflow -q` | 5 |
| L11-retencion | `python3 codigo/demo.py L11-retencion` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L11_retencion -q` | 5 |
| L12-restore-privacidad | `python3 codigo/demo.py L12-restore-privacidad` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L12_restore_privacidad -q` | 4 |
| L13-impacto | `python3 codigo/demo.py L13-impacto` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L13_impacto -q` | 4 |
| L14-privacidad-defecto | `python3 codigo/demo.py L14-privacidad-defecto` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L14_privacidad_defecto -q` | 4 |
| L15-acceso | `python3 codigo/demo.py L15-acceso` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L15_acceso -q` | 5 |
| L16-seudonimos | `python3 codigo/demo.py L16-seudonimos` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L16_seudonimos -q` | 4 |
| L17-logs | `python3 codigo/demo.py L17-logs` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L17_logs -q` | 4 |
| L18-agregacion | `python3 codigo/demo.py L18-agregacion` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L18_agregacion -q` | 4 |
| L19-contrato | `python3 codigo/demo.py L19-contrato` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L19_contrato -q` | 4 |
| L20-transferencia | `python3 codigo/demo.py L20-transferencia` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L20_transferencia -q` | 4 |
| L21-brecha | `python3 codigo/demo.py L21-brecha` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L21_brecha -q` | 5 |
| L22-anci-alcance | `python3 codigo/demo.py L22-anci-alcance` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L22_anci_alcance -q` | 5 |
| L23-significancia | `python3 codigo/demo.py L23-significancia` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L23_significancia -q` | 4 |
| L24-relojes | `python3 codigo/demo.py L24-relojes` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L24_relojes -q` | 5 |
| L25-rutas | `python3 codigo/demo.py L25-rutas` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L25_rutas -q` | 4 |
| L26-alcance | `python3 codigo/demo.py L26-alcance` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L26_alcance -q` | 5 |
| L27-custodia | `python3 codigo/demo.py L27-custodia` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L27_custodia -q` | 4 |
| L28-documento | `python3 codigo/demo.py L28-documento` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L28_documento -q` | 5 |
| L29-desafio | `python3 codigo/demo.py L29-desafio` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L29_desafio -q` | 5 |
| L30-lote | `python3 codigo/demo.py L30-lote` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L30_lote -q` | 6 |
| L31-dt | `python3 codigo/demo.py L31-dt` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L31_dt -q` | 4 |
| L32-supresion | `python3 codigo/demo.py L32-supresion` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L32_supresion -q` | 4 |
| L33-rag | `python3 codigo/demo.py L33-rag` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L33_rag -q` | 5 |
| L34-gate | `python3 codigo/demo.py L34-gate` | `python3 -m unittest discover -s tests -p test_laboratorios.py -k L34_gate -q` | 4 |

Todas las invocaciones individuales terminaron correctamente. Las salidas de CLI son JSON sintético; no contienen datos de producción.
