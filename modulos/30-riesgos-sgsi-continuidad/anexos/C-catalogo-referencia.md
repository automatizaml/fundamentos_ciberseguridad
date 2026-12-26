# C · Catálogo complementario de comandos y consultas (REFERENCIA Y UNA REFERENCIA CRUZADA)

A diferencia de [A](A-python-ejecutados.md), no se han ejecutado estos ejemplos. Son alternativas y consultas de referencia para reproducir, verificar y preparar evidencia de gestión. No consultar ni modificar sistemas reales. Precondición: raíz del módulo, archivos de aula; para SQL/servidores, exclusivamente instancia desechable propia autorizada con fixtures, conexión ya establecida con rol de solo lectura y sin datos reales. Las versiones de herramientas deben verificarse antes de usar. No instalar dependencias o llevar secretos al shell; no confundir ayuda/sintaxis con una prueba. Los comandos de producción/restauración se estudian en el módulo 27.

## Python y datos de aula

| ID | Comando (Bash/POSIX) | Interpretación y requisitos |
|---|---|---|
| C01 | `python3 -m unittest -h` | opciones de unittest; no verifica pruebas |
| C02 | `python3 -m json.tool --help` | opciones parser; Python 3.x |
| C03 | `python3 -B -c 'import sys; print(sys.version_info)'` | versión intérprete, no cumplimiento |
| C04 | `python3 -B -c 'import sqlite3; print(sqlite3.sqlite_version_info)'` | versión del motor |
| C05 | `python3 -B -c 'import csv; print(csv.excel.delimiter)'` | separador por defecto; nuestras plantillas usan ; |
| C06 | `python3 -B -c 'from pathlib import Path; print(len(list(Path("laboratorios").glob("*.md"))))'` | contar archivos de prácticas |
| C07 | `python3 -B -c 'from pathlib import Path; print(sorted(p.name for p in Path("plantillas").glob("*.csv")))'` | inventario de plantillas |
| C08 | `python3 -B -c 'import json; print(json.load(open("fixtures/gate-resultado.json"))["pending"])'` | pendientes del gate |
| C09 | `python3 -B -c 'import json; print(json.load(open("fixtures/integrador-resultado.json"))["decision"])'` | decisión educativa |
| C10 | `python3 -B -c 'import csv; print(next(csv.reader(open("plantillas/08-bia.csv"),delimiter=";")))'` | nombres campos BIA |
| C11 | `PYTHONPATH=codigo python3 -B -c 'from cuantitativo import any_event; print(any_event(.5,2))'` | horizonte 2 años |
| C12 | `PYTHONPATH=codigo python3 -B -c 'from cuantitativo import rate_for; print(rate_for(.5,2))'` | tasa para p en 2 años |
| C13 | `PYTHONPATH=codigo python3 -B -c 'from cuantitativo import zero_binomial; print(zero_binomial(30))'` | cobertura de muestra limitada |
| C14 | `PYTHONPATH=codigo python3 -B -c 'from cuantitativo import beta_update; print(beta_update(2,8,100,3))'` | prior y ensayos explícitos |
| C15 | `PYTHONPATH=codigo python3 -B -c 'from cuantitativo import triangle; print(triangle(2,2,20))'` | moda en mínimo |
| C16 | `PYTHONPATH=codigo python3 -B -c 'from cuantitativo import discrete_mean; print(discrete_mean([(0,.9),(5,.1)]))'` | mezcla simple |
| C17 | `PYTHONPATH=codigo python3 -B -c 'from cuantitativo import simulate,tail; print(tail(simulate(.6,2,5,20,5000,9),.99,20))'` | ES99; pocos eventos extremos |
| C18 | `PYTHONPATH=codigo python3 -B -c 'from cuantitativo import dependence; print(dependence(.2,.1))'` | dependencia condicional |
| C19 | `PYTHONPATH=codigo python3 -B -c 'from cuantitativo import treatment; print(treatment(.6,9e6,.1,.1,1e6,3e6,3,.1))'` | sensibilidad beneficio |
| C20 | `PYTHONPATH=codigo python3 -B -c 'from continuidad import backlog; print(backlog(100,120,1))'` | cola por falla corta |
| C21 | `PYTHONPATH=codigo python3 -B -c 'from continuidad import interval_queue; print(interval_queue(0,[(100,50),(100,200)]))'` | capacidad por intervalo |
| C22 | `PYTHONPATH=codigo python3 -B -c 'from gobierno import coverage; print(coverage(["UNKNOWN","NA"]))'` | cobertura 0 y aprobación concluyente indefinida |
| C23 | `PYTHONPATH=codigo python3 -B -c 'from gobierno import matrix_decision; print(matrix_decision(.21,4))'` | celda alta, no dinero |
| C24 | `PYTHONPATH=codigo python3 -B -c 'from gobierno import kri; print(kri(1,100,.02,"max","2026-12-26","2026-12-26",7))'` | menor es mejor |

## Archivos y evidencia de aula (GNU/Linux, macOS y PowerShell según tabla)

Estas consultas son de solo lectura de archivos propios del módulo. No dirijas a rutas de sistema ni carpetas de usuarios.

| ID | Comando | Plataforma/requisito/interpretación |
|---|---|---|
| C25 | `wc -w 18-monte-carlo.md` | POSIX; extensión de lección, no indicador de calidad |
| C26 | `ls -l fixtures/caso.json` | POSIX; metadatos, no autenticidad |
| C27 | `sha256sum fixtures/caso.json` | GNU coreutils; hash para cotejo |
| C28 | `shasum -a 256 fixtures/caso.json` | macOS con shasum; equivalente conceptual |
| C29 | `head -n 10 fixtures/regresion.txt` | POSIX; primeras líneas, no suite completa |
| C30 | `tail -n 5 fixtures/regresion.txt` | POSIX; resumen de suite |
| C31 | `grep -n 'NO_EJECUTADO' fixtures/gate-resultado.json` | POSIX; pendientes, no evidencia |
| C32 | `jq '.loss' fixtures/integrador-resultado.json` | jq instalado; resumen monetario |
| C33 | `jq '.rows[] \| select(.state=="FAIL")' fixtures/gate-resultado.json` | jq; filas fallidas (vacío no aprueba staging) |
| C34 | `jq '.criteria[] | select(.critical==true)' fixtures/caso.json` | jq; criterios críticos ficticios |
| C35 | `Get-FileHash fixtures/caso.json -Algorithm SHA256` | PowerShell 7/Windows; hash |
| C36 | `Get-Content fixtures/regresion.txt -Tail 5` | PowerShell |
| C37 | `Get-Content fixtures/integrador-resultado.json -Raw \| ConvertFrom-Json` | PowerShell; leer modelo |
| C38 | `Import-Csv plantillas/08-bia.csv -Delimiter ';' -Encoding UTF8` | PowerShell; revisar columnas |
| C39 | `Get-ChildItem plantillas -Filter *.csv` | PowerShell; inventario |
| C40 | `python3 -B -m unittest discover -s tests -k '*Quantitative.test_es_fraction' -v` | alternativa a suite; expresión exacta fnmatch; esta formulación se ejecuta en B (referencia cruzada, no contar aquí como nueva ejecución) |

## SQLite, PostgreSQL y SQL Server (consultas a fixtures aislados únicamente)

C41–C49 ilustran cómo comprobar versión, esquema, integridad o población de tablas de aula previamente creadas conforme módulos 18 y 27. No son pasos para conectarse a servidores; no ejecutar en datos reales. SQLite CLI tal vez no instalado; `:memory:` efímera. SQL PostgreSQL 17 y SQL Server (versión a verificar) únicamente sesión autorizada de destino de restore de prueba; algunas consultas requieren permiso de catálogo. Las tablas `aula_riesgos`, `aula_ejercicios` son nombres conceptuales, no existentes en este módulo.

| ID | Comando/consulta | Resultado esperado y límite |
|---|---|---|
| C41 | `sqlite3 :memory: "SELECT sqlite_version();"` | versión del CLI/motor, no versión Python |
| C42 | `sqlite3 :memory: "PRAGMA integrity_check;"` | ok para memoria vacía, no prueba de respaldo |
| C43 | `SELECT version();` | PostgreSQL, confirmar versión conectada de aula |
| C44 | `SELECT current_database(), current_user;` | PostgreSQL, confirmar contexto antes de cualquier ensayo; no guardar identidades reales |
| C45 | `SELECT state, count(*) FROM aula_ejercicios GROUP BY state;` | PostgreSQL/SQL Server, denominadores de tabla sintética |
| C46 | `SELECT count(*) FROM aula_riesgos WHERE owner IS NULL;` | filas sin dueño; no verificar autoridad |
| C47 | `SELECT @@VERSION;` | SQL Server, versión motor de aula |
| C48 | `SELECT DB_NAME(), DATABASEPROPERTYEX(DB_NAME(),'Recovery');` | SQL Server, DB autorizada, modelo recovery; no prueba cadena |
| C49 | `SELECT state, count(*) FROM aula_riesgos GROUP BY state;` | fixture, contar categorías, no sumar ordinales |

Referencias de herramientas: [Python](../referencia/fuentes.md#herramientas-de-laboratorio), GNU coreutils `man`/ayuda local, [jq manual](https://jqlang.org/manual/), [PowerShell](https://learn.microsoft.com/powershell/). No se utilizaron esas herramientas adicionales en la validación del módulo. Las consultas nativas son guías de staging NO_EJECUTADO y no describen sistemas de terceros.
