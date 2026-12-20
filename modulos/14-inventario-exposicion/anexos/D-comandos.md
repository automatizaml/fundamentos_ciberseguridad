# D — Comandos reproducibles: Python, Linux y archivos de aula

[Volver al módulo](../README.md)

Ejecutados desde la raíz del módulo con Bash, Python 3.12 y Linux. No usar otras rutas, sistemas o datos. Ningún comando inventaría equipos ajenos ni realiza descubrimiento de red; el script de sockets crea y observa sus propios endpoints loopback efímeros. Los comandos de versión no interrogan la red. El retorno 0 no demuestra seguridad de producción.

| Comando | Propósito | Resultado |
|---|---|---|
| `python3 --version` | Versión intérprete | retorno 0, salida presente |
| `ss -V` | Versión iproute2 (sin consultar sockets) | retorno 0, salida presente |
| `ip -V` | Versión ip (sin consultar interfaces) | retorno 0, salida presente |
| `uname -s` | Familia de kernel | retorno 0, salida presente |
| `uname -m` | Arquitectura | retorno 0, salida presente |
| `python3 -B -m unittest discover -s tests -q` | Suite completa | 142 pruebas OK |
| `python3 -B -m json.tool fixtures/portal.json` | Validar JSON de aula | retorno 0, salida presente |
| `wc -l codigo/*.py` | Extensión de fuentes | retorno 0, salida presente |
| `wc -w 0*.md 1*.md` | Extensión de lecciones | retorno 0, salida presente |
| `sha256sum fixtures/portal.json` | Identificar fixture local | retorno 0, salida presente |
| `sha256sum codigo/socket_local.py` | Identificar instrumento propio | retorno 0, salida presente |
| `grep -n "^def " codigo/capas.py` | Ubicar funciones de composición | retorno 0, salida presente |
| `grep -n "^class " codigo/identidad.py` | Ubicar tipos de inventario | retorno 0, salida presente |
| `grep -n "class " tests/test_inventario.py` | Índice de clases de pruebas | retorno 0, salida presente |
| `grep -n "cobertura" codigo/deriva.py` | Lectura del contrato de cobertura | retorno 0, salida presente |
| `grep -n "vigente" codigo/metricas.py` | Leer tratamiento de frescura | retorno 0, salida presente |
| `head -n 12 codigo/integrador.py` | Leer entradas de modelo | retorno 0, salida presente |
| `python3 -B -m unittest discover -s tests -k IntegracionTest -v` | Prueba integrada con nombres | 5 pruebas OK |
| `set -o pipefail; python3 -B codigo/integrador.py \| python3 -B -m json.tool` | Salida integrada con formato | retorno 0, salida presente |
| `python3 -B codigo/capas.py` | Demostración original: capas | retorno 0, salida presente |
| `grep -n '^def ' codigo/capas.py` | Índice de funciones: capas | retorno 0, salida presente |
| `python3 -B codigo/certificados.py` | Demostración original: certificados | retorno 0, salida presente |
| `grep -n '^def ' codigo/certificados.py` | Índice de funciones: certificados | retorno 0, salida presente |
| `python3 -B codigo/cloud.py` | Demostración original: cloud | retorno 0, salida presente |
| `grep -n '^def ' codigo/cloud.py` | Índice de funciones: cloud | retorno 0, salida presente |
| `python3 -B codigo/dependencias.py` | Demostración original: dependencias | retorno 0, salida presente |
| `grep -n '^def ' codigo/dependencias.py` | Índice de funciones: dependencias | retorno 0, salida presente |
| `python3 -B codigo/deriva.py` | Demostración original: deriva | retorno 0, salida presente |
| `grep -n '^def ' codigo/deriva.py` | Índice de funciones: deriva | retorno 0, salida presente |
| `python3 -B codigo/direcciones.py` | Demostración original: direcciones | retorno 0, salida presente |
| `grep -n '^def ' codigo/direcciones.py` | Índice de funciones: direcciones | retorno 0, salida presente |
| `python3 -B codigo/dns_fixture.py` | Demostración original: dns_fixture | retorno 0, salida presente |
| `grep -n '^def ' codigo/dns_fixture.py` | Índice de funciones: dns_fixture | retorno 0, salida presente |
| `python3 -B codigo/identidad.py` | Demostración original: identidad | retorno 0, salida presente |
| `grep -n '^def ' codigo/identidad.py` | Índice de funciones: identidad | retorno 0, salida presente |
| `python3 -B codigo/identidades.py` | Demostración original: identidades | retorno 0, salida presente |
| `grep -n '^def ' codigo/identidades.py` | Índice de funciones: identidades | retorno 0, salida presente |
| `python3 -B codigo/integrador.py` | Demostración original: integrador | retorno 0, salida presente |
| `grep -n '^def ' codigo/integrador.py` | Índice de funciones: integrador | retorno 0, salida presente |
| `python3 -B codigo/metricas.py` | Demostración original: metricas | retorno 0, salida presente |
| `grep -n '^def ' codigo/metricas.py` | Índice de funciones: metricas | retorno 0, salida presente |
| `python3 -B codigo/observaciones.py` | Demostración original: observaciones | retorno 0, salida presente |
| `grep -n '^def ' codigo/observaciones.py` | Índice de funciones: observaciones | retorno 0, salida presente |
| `python3 -B codigo/proxy.py` | Demostración original: proxy | retorno 0, salida presente |
| `grep -n '^def ' codigo/proxy.py` | Índice de funciones: proxy | retorno 0, salida presente |
| `python3 -B codigo/publicaciones.py` | Demostración original: publicaciones | retorno 0, salida presente |
| `grep -n '^def ' codigo/publicaciones.py` | Índice de funciones: publicaciones | retorno 0, salida presente |
| `python3 -B codigo/servicios.py` | Demostración original: servicios | retorno 0, salida presente |
| `grep -n '^def ' codigo/servicios.py` | Índice de funciones: servicios | retorno 0, salida presente |
| `python3 -B codigo/socket_local.py` | Demostración original: socket_local | retorno 0, salida presente |
| `grep -n '^def ' codigo/socket_local.py` | Índice de funciones: socket_local | retorno 0, salida presente |
| `python3 -B codigo/software.py` | Demostración original: software | retorno 0, salida presente |
| `grep -n '^def ' codigo/software.py` | Índice de funciones: software | retorno 0, salida presente |
| `python3 -B -m unittest discover -s tests -k IdentidadTest -q` | Regresión de IdentidadTest (9 casos) | 9 pruebas OK |
| `python3 -B -m unittest discover -s tests -k IdentidadTest.test_distintos -q` | Caso aislado: test_distintos | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k IdentidadTest.test_colision -q` | Caso aislado: test_colision | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ObservacionesTest -q` | Regresión de ObservacionesTest (11 casos) | 11 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ObservacionesTest.test_conflicto -q` | Caso aislado: test_conflicto | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ObservacionesTest.test_referencias -q` | Caso aislado: test_referencias | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DireccionesTest -q` | Regresión de DireccionesTest (19 casos) | 19 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DireccionesTest.test_loopback -q` | Caso aislado: test_loopback | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DireccionesTest.test_ipv6_loopback -q` | Caso aislado: test_ipv6_loopback | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k SocketTest -q` | Regresión de SocketTest (5 casos) | 5 pruebas OK |
| `python3 -B -m unittest discover -s tests -k SocketTest.test_reales -q` | Caso aislado: test_reales | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k SocketTest.test_filtra -q` | Caso aislado: test_filtra | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ServiciosTest -q` | Regresión de ServiciosTest (5 casos) | 5 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ServiciosTest.test_activo -q` | Caso aislado: test_activo | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ServiciosTest.test_socket -q` | Caso aislado: test_socket | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DNSTest -q` | Regresión de DNSTest (11 casos) | 11 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DNSTest.test_a -q` | Caso aislado: test_a | 2 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DNSTest.test_aaaa -q` | Caso aislado: test_aaaa | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k PublicacionesTest -q` | Regresión de PublicacionesTest (11 casos) | 11 pruebas OK |
| `python3 -B -m unittest discover -s tests -k PublicacionesTest.test_loopback -q` | Caso aislado: test_loopback | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k PublicacionesTest.test_wildcard -q` | Caso aislado: test_wildcard | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CapasTest -q` | Regresión de CapasTest (8 casos) | 8 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CapasTest.test_permite -q` | Caso aislado: test_permite | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CapasTest.test_denegacion -q` | Caso aislado: test_denegacion | 2 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CloudTest -q` | Regresión de CloudTest (10 casos) | 10 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CloudTest.test_sg_perm -q` | Caso aislado: test_sg_perm | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CloudTest.test_sg_den -q` | Caso aislado: test_sg_den | 2 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ProxyTest -q` | Regresión de ProxyTest (6 casos) | 6 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ProxyTest.test_ok -q` | Caso aislado: test_ok | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k ProxyTest.test_ausencia -q` | Caso aislado: test_ausencia | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CertTest -q` | Regresión de CertTest (7 casos) | 7 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CertTest.test_proximo -q` | Caso aislado: test_proximo | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k CertTest.test_vigente -q` | Caso aislado: test_vigente | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k SoftwareTest -q` | Regresión de SoftwareTest (7 casos) | 7 pruebas OK |
| `python3 -B -m unittest discover -s tests -k SoftwareTest.test_conteo -q` | Caso aislado: test_conteo | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k SoftwareTest.test_ausente -q` | Caso aislado: test_ausente | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k IdentidadesTest -q` | Regresión de IdentidadesTest (5 casos) | 5 pruebas OK |
| `python3 -B -m unittest discover -s tests -k IdentidadesTest.test_igual -q` | Caso aislado: test_igual | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k IdentidadesTest.test_adicional -q` | Caso aislado: test_adicional | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DependenciasTest -q` | Regresión de DependenciasTest (5 casos) | 5 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DependenciasTest.test_transitiva -q` | Caso aislado: test_transitiva | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DependenciasTest.test_ciclo -q` | Caso aislado: test_ciclo | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DerivaTest -q` | Regresión de DerivaTest (8 casos) | 8 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DerivaTest.test_nuevo -q` | Caso aislado: test_nuevo | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k DerivaTest.test_cambiado -q` | Caso aislado: test_cambiado | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MetricasTest -q` | Regresión de MetricasTest (10 casos) | 10 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MetricasTest.test_cobertura -q` | Caso aislado: test_cobertura | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k MetricasTest.test_vencida -q` | Caso aislado: test_vencida | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k IntegracionTest -q` | Regresión de IntegracionTest (5 casos) | 5 pruebas OK |
| `python3 -B -m unittest discover -s tests -k IntegracionTest.test_no_inferir -q` | Caso aislado: test_no_inferir | 1 pruebas OK |
| `python3 -B -m unittest discover -s tests -k IntegracionTest.test_discrepancia -q` | Caso aislado: test_discrepancia | 1 pruebas OK |

**104 comandos ejecutados y verificados.** La suite completa se cuenta una sola vez en los 142 tests distintos; los filtros son repeticiones pedagógicas.
