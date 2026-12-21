# D — Catálogo de comandos reproducibles

[Volver al módulo](../README.md)

Desde la raíz del módulo, Bash/Python 3.12 y dpkg 1.22.22. Se ejecutaron todos; sin lectura de inventario del host, conexiones externas, modificaciones ni instalación. Los comandos dpkg únicamente comparan versiones ficticias. En shell, retorno 0 de comparación equivale a verdadero, 1 a falso, otro puede ser error; aquí se escogieron relaciones verdaderas.

| Comando | Propósito | Resultado verificado |
|---|---|---|
| `python3 --version` | Versión Python | retorno 0 |
| `dpkg --version` | Versión del comparador | retorno 0 |
| `uname -s` | Familia kernel | retorno 0 |
| `uname -m` | Arquitectura | retorno 0 |
| `python3 -B -m unittest discover -s tests -q` | Suite completa | 149 pruebas OK |
| `python3 -B -m json.tool fixtures/cartera.json` | Validar JSON sintético | retorno 0 |
| `sha256sum fixtures/cartera.json` | Huella del fixture público | retorno 0 |
| `sha256sum codigo/cvss31.py` | Huella del algoritmo local | retorno 0 |
| `sha256sum codigo/cvss40.py` | Huella del parser/MacroVector | retorno 0 |
| `wc -l codigo/*.py` | Longitud del código | retorno 0 |
| `wc -w [0-9][0-9]-*.md` | Extensión de teoría | retorno 0 |
| `grep -n '^BASE=' codigo/cvss31.py` | Campos CVSS base | retorno 0 |
| `grep -n '^ALLOWED=' codigo/cvss40.py` | Contrato de sintaxis | retorno 0 |
| `grep -n 'MISS' codigo/cvss31.py` | Localizar traza modificada | retorno 0 |
| `grep -n 'score' codigo/cvss40.py` | Ausencia deliberada de scoring | retorno 0 |
| `grep -n 'kev' codigo/prioridad.py` | Política de prioridad | retorno 0 |
| `set -o pipefail; python3 -B codigo/integrador.py \| python3 -B -m json.tool` | Integración JSON legible | retorno 0 |
| `python3 -B codigo/aplicabilidad.py` | Demo aplicabilidad | retorno 0 |
| `grep -n '^def ' codigo/aplicabilidad.py` | Funciones aplicabilidad | retorno 0 |
| `python3 -B codigo/autorizacion.py` | Demo autorizacion | retorno 0 |
| `grep -n '^def ' codigo/autorizacion.py` | Funciones autorizacion | retorno 0 |
| `python3 -B codigo/cvss31.py` | Demo cvss31 | retorno 0 |
| `grep -n '^def ' codigo/cvss31.py` | Funciones cvss31 | retorno 0 |
| `python3 -B codigo/cvss40.py` | Demo cvss40 | retorno 0 |
| `grep -n '^def ' codigo/cvss40.py` | Funciones cvss40 | retorno 0 |
| `python3 -B codigo/debian.py` | Demo debian | retorno 0 |
| `grep -n '^def ' codigo/debian.py` | Funciones debian | retorno 0 |
| `python3 -B codigo/epss.py` | Demo epss | retorno 0 |
| `grep -n '^def ' codigo/epss.py` | Funciones epss | retorno 0 |
| `python3 -B codigo/integrador.py` | Demo integrador | retorno 0 |
| `grep -n '^def ' codigo/integrador.py` | Funciones integrador | retorno 0 |
| `python3 -B codigo/limites.py` | Demo limites | retorno 0 |
| `grep -n '^def ' codigo/limites.py` | Funciones limites | retorno 0 |
| `python3 -B codigo/metricas.py` | Demo metricas | retorno 0 |
| `grep -n '^def ' codigo/metricas.py` | Funciones metricas | retorno 0 |
| `python3 -B codigo/prioridad.py` | Demo prioridad | retorno 0 |
| `grep -n '^def ' codigo/prioridad.py` | Funciones prioridad | retorno 0 |
| `python3 -B codigo/registros.py` | Demo registros | retorno 0 |
| `grep -n '^def ' codigo/registros.py` | Funciones registros | retorno 0 |
| `python3 -B codigo/remediacion.py` | Demo remediacion | retorno 0 |
| `grep -n '^def ' codigo/remediacion.py` | Funciones remediacion | retorno 0 |
| `python3 -B codigo/sbom.py` | Demo sbom | retorno 0 |
| `grep -n '^def ' codigo/sbom.py` | Funciones sbom | retorno 0 |
| `python3 -B codigo/senales.py` | Demo senales | retorno 0 |
| `grep -n '^def ' codigo/senales.py` | Funciones senales | retorno 0 |
| `python3 -B codigo/triage.py` | Demo triage | retorno 0 |
| `grep -n '^def ' codigo/triage.py` | Funciones triage | retorno 0 |
| `python3 -B codigo/versiones.py` | Demo versiones | retorno 0 |
| `grep -n '^def ' codigo/versiones.py` | Funciones versiones | retorno 0 |
| `python3 -B codigo/vex.py` | Demo vex | retorno 0 |
| `grep -n '^def ' codigo/vex.py` | Funciones vex | retorno 0 |
| `python3 -B -m unittest discover -s tests -k LimitesTest -q` | Clase LimitesTest (9 casos) | 9 pruebas OK |
| `python3 -B -m unittest discover -s tests -k LimitesTest.test_valid -q` | Caso específico test_valid | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k LimitesTest.test_vacio -q` | Caso específico test_vacio | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k AutorizacionTest -q` | Clase AutorizacionTest (7 casos) | 7 pruebas OK |
| `python3 -B -m unittest discover -s tests -k AutorizacionTest.test_propio -q` | Caso específico test_propio | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k AutorizacionTest.test_otro_dueno -q` | Caso específico test_otro_dueno | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k RegistrosTest -q` | Clase RegistrosTest (6 casos) | 6 pruebas OK |
| `python3 -B -m unittest discover -s tests -k RegistrosTest.test_publicado -q` | Caso específico test_publicado | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k RegistrosTest.test_conflicto -q` | Caso específico test_conflicto | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k VersionesTest -q` | Clase VersionesTest (12 casos) | 12 pruebas OK |
| `python3 -B -m unittest discover -s tests -k VersionesTest.test_numerico -q` | Caso específico test_numerico | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k VersionesTest.test_rc -q` | Caso específico test_rc | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DebianTest -q` | Clase DebianTest (7 casos) | 7 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DebianTest.test_revision -q` | Caso específico test_revision | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DebianTest.test_prerelease -q` | Caso específico test_prerelease | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k AplicabilidadTest -q` | Clase AplicabilidadTest (8 casos) | 8 pruebas OK |
| `python3 -B -m unittest discover -s tests -k AplicabilidadTest.test_falta_config -q` | Caso específico test_falta_config | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k AplicabilidadTest.test_ausente -q` | Caso específico test_ausente | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k VexTest -q` | Clase VexTest (7 casos) | 7 pruebas OK |
| `python3 -B -m unittest discover -s tests -k VexTest.test_ok -q` | Caso específico test_ok | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k VexTest.test_build -q` | Caso específico test_build | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CVSS31Test -q` | Clase CVSS31Test (19 casos) | 19 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CVSS31Test.test_98 -q` | Caso específico test_98 | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CVSS31Test.test_75 -q` | Caso específico test_75 | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CVSS40Test -q` | Clase CVSS40Test (14 casos) | 14 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CVSS40Test.test_base -q` | Caso específico test_base | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CVSS40Test.test_bt -q` | Caso específico test_bt | 2 pruebas OK |
| `python3 -B -m unittest discover -s tests -k EPSSTest -q` | Clase EPSSTest (12 casos) | 12 pruebas OK |
| `python3 -B -m unittest discover -s tests -k EPSSTest.test_tp -q` | Caso específico test_tp | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k EPSSTest.test_fp -q` | Caso específico test_fp | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k SenalesTest -q` | Clase SenalesTest (8 casos) | 8 pruebas OK |
| `python3 -B -m unittest discover -s tests -k SenalesTest.test_prob -q` | Caso específico test_prob | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k SenalesTest.test_percentil -q` | Caso específico test_percentil | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k PrioridadTest -q` | Clase PrioridadTest (9 casos) | 9 pruebas OK |
| `python3 -B -m unittest discover -s tests -k PrioridadTest.test_kev -q` | Caso específico test_kev | 2 pruebas OK |
| `python3 -B -m unittest discover -s tests -k PrioridadTest.test_impacto -q` | Caso específico test_impacto | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k RemediacionTest -q` | Clase RemediacionTest (7 casos) | 7 pruebas OK |
| `python3 -B -m unittest discover -s tests -k RemediacionTest.test_ok -q` | Caso específico test_ok | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k RemediacionTest.test_autorizacion -q` | Caso específico test_autorizacion | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MetricasTest -q` | Clase MetricasTest (8 casos) | 8 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MetricasTest.test_universo -q` | Caso específico test_universo | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MetricasTest.test_vencidos -q` | Caso específico test_vencidos | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k SBOMTest -q` | Clase SBOMTest (6 casos) | 6 pruebas OK |
| `python3 -B -m unittest discover -s tests -k SBOMTest.test_version -q` | Caso específico test_version | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k SBOMTest.test_digest -q` | Caso específico test_digest | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k TriageTest -q` | Clase TriageTest (5 casos) | 5 pruebas OK |
| `python3 -B -m unittest discover -s tests -k TriageTest.test_conflicto -q` | Caso específico test_conflicto | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k TriageTest.test_dup -q` | Caso específico test_dup | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k IntegracionTest -q` | Clase IntegracionTest (5 casos) | 5 pruebas OK |
| `python3 -B -m unittest discover -s tests -k IntegracionTest.test_total -q` | Caso específico test_total | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k IntegracionTest.test_falta_score -q` | Caso específico test_falta_score | 1 pruebas OK |
| `dpkg --compare-versions '1.2-1' lt '1.2-2'` | Comparación solo cadenas de aula | retorno 0 |
| `dpkg --compare-versions '1.2~rc1-1' lt '1.2-1'` | Comparación solo cadenas de aula | retorno 0 |
| `dpkg --compare-versions '1:1.0-1' gt '2.0-1'` | Comparación solo cadenas de aula | retorno 0 |
| `dpkg --compare-versions '1.2-1' eq '1.2-1'` | Comparación solo cadenas de aula | retorno 0 |
| `dpkg --compare-versions '1.2-1ubuntu1' lt '1.2-1ubuntu2'` | Comparación solo cadenas de aula | retorno 0 |
| `dpkg --compare-versions '1.2-1' lt '1.2-1+deb12u1'` | Comparación solo cadenas de aula | retorno 0 |

**108 comandos ejecutados.** Los filtros repiten casos de la suite; no se suman como pruebas distintas.
