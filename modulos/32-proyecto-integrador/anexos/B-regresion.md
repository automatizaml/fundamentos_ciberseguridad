# Cómo leer la regresión

Las 94 pruebas son métodos unittest ejecutados: API ASGI con SQLite, KDF/AEAD, TLS real loopback, métricas/operación/inspección estática, manifiesto y Ed25519. Fixtures independientes; en varios métodos existen varios subcasos (no contados como pruebas adicionales). Se ejecutó también un recorrido manual temporal y 69 invocaciones filtradas. No convertir número de pruebas en cobertura porcentual.

| Fichero | Alcance |
|---|---|
| tests/test_integrator.py | autenticación, autorización, DTO/headers, transacciones, evidencia, RAG, backup |
| tests/test_loopback.py | TLS servidor real, CA correcta, rechazo sin CA |
| tests/test_ops.py | SLO, RTO/RPO, incidentes, gate y YAML |
| tests/test_supply.py | manifiesto de fuentes, clave Ed25519, paquetes observados |

Cada test tiene oráculo explícito. Se verifica estado DB, no sólo status HTTP, cuando es relevante. Si una prueba falla, no alterar oráculo para ocultar bug. Añadir caso mínimo reproducible y retest completo. Para staging replicar tests nativos de Postgres/compose/edge y ampliar a escenarios reales autorizados con datos ficticios. No hay prueba de rendimiento, escaneo CVE/secretos ni de cumplimiento legal.
