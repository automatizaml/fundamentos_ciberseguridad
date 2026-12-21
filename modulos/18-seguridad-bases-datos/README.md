# Módulo 18 — Inyección SQL y seguridad de bases de datos

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Módulo 17](../17-arquitectura-devsecops/README.md)

**Versión 0.18 — 21 de diciembre de 2026.** Parte V: seguridad de aplicaciones. Disponible para revisión editorial.

## Propósito

Comprender cómo una base relacional procesa instrucciones, mantiene integridad y aplica controles; diseñar un sistema multitenant que separe sintaxis de datos, identidad de autorización, privilegio de negocio, integridad de confidencialidad y seguridad de continuidad. Caso: SaaS documental de firma lógica y recuperación RAG, con dos organizaciones ficticias. Se profundiza en PostgreSQL 17, roles, RLS, conexión y operación, con analogías al desarrollo FastAPI, SQLAlchemy, Odoo y People Analytics.

## Objetivos medibles

- Distinguir Parse/Bind/Execute, construir consultas fijas parametrizadas y componer sólo fragmentos de lista permitida.
- Reconocer inyección SQL de manera defensiva, incluyendo segundo orden, errores, patrones LIKE, tipos y límites.
- Diseñar PK/FK compuestas, resolver tenant autorizado, evaluar ACL, ownership, roles, RLS USING/WITH CHECK y FORCE.
- Comparar roles dedicados con contexto transaccional confiable y comprobar limpieza de conexiones, sin confundir GUC con autenticación.
- Validar estados de negocio, CAS, rollback, concurrencia, proyección y trazabilidad.
- Diseñar autenticación de DB, TLS/HBA, secretos, funciones, vistas, ORM, auditoría, presupuesto, migración y restauración.
- Preservar ámbito en RAG, BI y copias externas, y mantener evidencia pendiente sin declarar aprobación de producción.

## Entorno y alcance

Python 3.12.16, SQLite 3.55.0 (tablas STRICT requieren SQLite >=3.37); biblioteca estándar. Los programas locales operan con fixtures en memoria, excepto concurrencia con dos conexiones a archivo propio temporal creado y eliminado por TemporaryDirectory. Sin red, DSN, credenciales o datos reales. No se instaló PostgreSQL, psycopg, SQLAlchemy, Odoo o Docker. Se preparó un taller nativo PostgreSQL 17 exclusivamente para un clúster temporal, socket Unix privado, sin TCP; **no ejecutado en la edición**. Los modelos y pruebas SQLite no acreditan RLS de PostgreSQL. Prerrequisitos: módulos 04/10/13/16/17; terminal Bash (o equivalente para programas Python), bases relacionales básicas.

## Ruta de estudio

| Lección | Laboratorio | Programa |
|---|---|---|
| [18.01 — El motor relacional: del SQL al resultado](01-motor.md) | [A](laboratorios/A-motor.md) | [motor.py](codigo/motor.py) |
| [18.02 — Inyección SQL: límites entre gramática y valores](02-parametros.md) | [B](laboratorios/B-parametros.md) | [parametros.py](codigo/parametros.py) |
| [18.03 — SQL dinámico controlado, orden, filtros e identificadores](03-dinamica.md) | [C](laboratorios/C-dinamica.md) | [dinamica.py](codigo/dinamica.py) |
| [18.04 — LIKE, patrones, Unicode, tipos y semántica de búsqueda](04-busqueda.md) | [D](laboratorios/D-busqueda.md) | [busqueda.py](codigo/busqueda.py) |
| [18.05 — Diseño multitenant: claves, modelos, fronteras y autoridad](05-modelo.md) | [E](laboratorios/E-modelo.md) | [modelo.py](codigo/modelo.py) |
| [18.06 — Identidad de usuario, autorización por objeto, ACL y tenant](06-identidad.md) | [F](laboratorios/F-identidad.md) | [identidad.py](codigo/identidad.py) |
| [18.07 — Roles PostgreSQL, ownership, GRANT, REVOKE y mínimo privilegio](07-roles.md) | [G](laboratorios/G-roles.md) | [roles.py](codigo/roles.py) |
| [18.08 — Row Level Security: álgebra, USING, WITH CHECK, FORCE y casos límite](08-rls.md) | [H](laboratorios/H-rls.md) | [rls.py](codigo/rls.py) |
| [18.09 — Contexto de tenant, variables transaccionales y pooling](09-pool.md) | [I](laboratorios/I-pool.md) | [pool.py](codigo/pool.py) |
| [18.10 — Integridad referencial y reglas de negocio: claves compuestas, NULL y restricciones](10-restricciones.md) | [J](laboratorios/J-restricciones.md) | [restricciones.py](codigo/restricciones.py) |
| [18.11 — ACID, WAL, estados de negocio, atomicidad y transacciones](11-transacciones.md) | [K](laboratorios/K-transacciones.md) | [transacciones.py](codigo/transacciones.py) |
| [18.12 — MVCC, aislamiento, bloqueo, control optimista y reintentos](12-concurrencia.md) | [L](laboratorios/L-concurrencia.md) | [concurrencia.py](codigo/concurrencia.py) |
| [18.13 — Vistas, proyecciones, permisos de columnas y exposición indirecta](13-vistas.md) | [M](laboratorios/M-vistas.md) | [vistas.py](codigo/vistas.py) |
| [18.14 — ORM, FastAPI, SQLAlchemy, Odoo y consultas parametrizadas](14-orm.md) | [N](laboratorios/N-orm.md) | [orm.py](codigo/orm.py) |
| [18.15 — Red, pg_hba.conf, TLS, SCRAM, secretos y conexión segura](15-conexion.md) | [O](laboratorios/O-conexion.md) | [conexion.py](codigo/conexion.py) |
| [18.16 — Funciones, procedimientos, triggers, search_path y privilegios](16-funciones.md) | [P](laboratorios/P-funciones.md) | [funciones.py](codigo/funciones.py) |
| [18.17 — Auditoría, seguridad de logs, métricas y detección de deriva](17-auditoria.md) | [Q](laboratorios/Q-auditoria.md) | [auditoria.py](codigo/auditoria.py) |
| [18.18 — Disponibilidad, planes, cuotas, índices y límites de recursos](18-presupuesto.md) | [R](laboratorios/R-presupuesto.md) | [presupuesto.py](codigo/presupuesto.py) |
| [18.19 — Cifrado, copias, restauración, WAL y Point-In-Time Recovery](19-respaldo.md) | [S](laboratorios/S-respaldo.md) | [respaldo.py](codigo/respaldo.py) |
| [18.20 — Migraciones seguras, DDL, índices, compatibilidad y rollback](20-migracion.md) | [T](laboratorios/T-migracion.md) | [migracion.py](codigo/migracion.py) |
| [18.21 — PostgreSQL y RAG: aislamiento de documentos, fragmentos, vectores y agentes](21-rag.md) | [U](laboratorios/U-rag.md) | [rag.py](codigo/rag.py) |
| [18.22 — BI, People Analytics, consultas agregadas y privacidad](22-analitica.md) | [V](laboratorios/V-analitica.md) | [analitica.py](codigo/analitica.py) |
| [18.23 — SQLSTATE, errores, observabilidad y tratamiento de fallos](23-errores.md) | [W](laboratorios/W-errores.md) | [errores.py](codigo/errores.py) |
| [18.24 — Proyecto integrador: seguridad de datos de un SaaS multitenant](24-integrador.md) | [X](laboratorios/X-integrador.md) | [integrador.py](codigo/integrador.py) |
| [18.25 — Taller avanzado PostgreSQL nativo: roles efectivos, RLS y contexto](25-postgresql-nativo.md) | [PG nativo](postgresql/README.md) (no ejecutado) | — |
| [18.26 — Tipos PostgreSQL avanzados: JSONB, arrays, búsqueda, particiones y UPSERT](26-tipos-advanced.md) | Plantillas y diseño | — |
| [18.27 — Protección de datos persistidos: cifrado, secretos, privilegios de administración y retención](27-proteccion-datos.md) | Plantillas y diseño | — |
| [18.28 — Plan de adopción para SaaS y verificación continua de PostgreSQL](28-checklist.md) | Plantillas y diseño | — |

## Complemento práctico PostgreSQL 17 (no ejecutado)

- [Instrucciones y límites](postgresql/README.md) · [Wrapper local Bash](postgresql/ejecutar-local.sh)
- [01. Roles y RLS](postgresql/01-controles.sql): políticas, FORCE, privilegios de columna, FK y actualización condicional.
- [02. Contexto transaccional](postgresql/02-contexto-transaccional.sql): ajuste local y limpieza después de commit/rollback.
- [03. Funciones y privilegios](postgresql/03-funciones-privilegios.sql): invoker, search_path y permisos efectivos.
- [04. Guía de integración psycopg/SQLAlchemy](postgresql/04-patrones-driver.md): patrones de consulta y transacción no ejecutados.

## Anexos

- [A. Comandos de Python, laboratorios y regresión](anexos/A-comandos-python.md): 100 ejecutados.
- [B. Consultas específicas y oráculos](anexos/B-observacion.md): 53 ejecutados.
- [C. Catálogo PostgreSQL y psql](anexos/C-postgresql.md): 82 referencias no ejecutadas.
- [D. Consultas de herramientas y plataformas](anexos/D-plataformas.md): 34 no ejecutadas.
- [E. Recetas de diagnóstico](anexos/E-recetas.md): 50.

## Fixtures

[Descripción](fixtures/README.md) · [Documentos](fixtures/documentos.csv) · [Actores](fixtures/actores.csv) · [Controles](fixtures/controles.json)

## Plantillas

- [01-inventario.csv](plantillas/01-inventario.csv)
- [02-roles.csv](plantillas/02-roles.csv)
- [03-politicas.csv](plantillas/03-politicas.csv)
- [04-matriz-autorizacion.csv](plantillas/04-matriz-autorizacion.csv)
- [05-consultas.csv](plantillas/05-consultas.csv)
- [06-pool.csv](plantillas/06-pool.csv)
- [07-conexion.csv](plantillas/07-conexion.csv)
- [08-restauracion.csv](plantillas/08-restauracion.csv)
- [09-salida-datos.csv](plantillas/09-salida-datos.csv)
- [10-gate.csv](plantillas/10-gate.csv)
- [11-informe.md](plantillas/11-informe.md)

## Ejecución y resultados

Desde la raíz del módulo:

```bash
python3 -B -m unittest discover -s tests -v
python3 -B codigo/transacciones.py
python3 -B codigo/concurrencia.py
python3 -B codigo/integrador.py
```

**Resultados observados:** 132 métodos de prueba aprobados sin saltos; seis métodos de matriz recorren 78 subcasos (no se cuentan como métodos adicionales). 24 programas y 24 laboratorios verificados, 153 comandos ejecutados (100+53), 116 referencias no ejecutadas (82+34), 50 recetas, 11 plantillas. Tres scripts PostgreSQL preparados y validados sólo de forma estática, sin motor. Shell con bash -n OK.

Integrador: 10/15 checks PASA_LOCAL (incluyen dos modelos declarativos), cinco NO_EJECUTADO (RLS PG, roles PG, TLS/HBA, pool real, PITR). Gate PENDIENTE. Firma lógica, rollback, compare-and-swap entre dos conexiones y restore de memoria observados; no firma criptográfica, ni RLS operativa ni recuperación PG real.

[Evaluación](evaluacion.md) · [Soluciones](soluciones.md) · [Glosario](glosario.md) · [Registro técnico de pruebas](registro-pruebas.md) · [Referencias R293–R325](../../docs/referencias.md)

**Siguiente unidad:** [Módulo 19 — XSS, CSRF, SSRF, archivos y control de acceso](../19-seguridad-web/README.md).
