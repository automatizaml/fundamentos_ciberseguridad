# Registro técnico — 26-12-2026

Debian 13 Linux 6.18.64 x86_64, Python 3.12.16, SQLite 3.55.0, OpenSSL 3.5.10; biblioteca estándar. Ejecuciones offline, fixtures y temporales propios. 26 mecanismos, 26 demos, 26 clases, 100 tests individuales, una suite, un gate, 28 CLI: 182 invocaciones directas verificadas. Se excluyen repeticiones internas/desarrollo.

| Registro | Resultado |
|---|---|
| [Regresión](fixtures/regresion.txt) | 100 pruebas OK |
| [Demos](fixtures/demos-observadas.json) | 26 resultados |
| [Python](fixtures/comandos-python.json) | 154 invocaciones |
| [CLI](fixtures/comandos-cli.json) | 28 exit 0 sobre fixtures |
| [Integrador](fixtures/integrador-resultado.json) | 6 pares, 2 PASS/2 FAIL/1 PARTIAL/1 UNKNOWN declarados en caso ficticio |
| [Gate](fixtures/gate-resultado.json) | 26 PASA_LOCAL, 36 NO_EJECUTADO, PENDIENTE |

SHA-256 y manifests sobre bytes de aula; cadena hash de estados con head; cálculos de muestra reproducible y límite binomial sólo bajo supuestos; contratos de alcance/admisibilidad/fallo/cierre y métricas propios. SQLite en memoria capa app por tenant, backup API a archivos nuevos en temporales, CAS real con rollback. Sin RLS nativo, autenticación, APIs de red, motores de plataforma, escaneo, cambios de infraestructura, datos privados, evaluación de activos reales o certificación. Los hallazgos declarados del caso son hipotéticos. No se ejecutaron consultas de C como paquete, aunque algunas análogas a H se validaron localmente. 
