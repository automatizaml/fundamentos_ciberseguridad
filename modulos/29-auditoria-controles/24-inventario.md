# 24. Activos, versiones y dependencias auditables

[Índice](README.md)

**Objetivo: reconciliar inventario, release y runtime sin escaneo.**

## Desarrollo

Un inventario incompleto impide afirmar cobertura. Reconcile_assets obtiene missing y unmanaged por IDs únicos. dependency_check compara catálogo release y versión observada, distingue faltante, inesperada y drift. No determina automáticamente vulnerabilidad: una versión distinta puede ser update aprobado, o incompatibilidad; comprobar aplicabilidad CVE, backports y proveedor (M15). No consultar sistemas externos ni hacer scanning.

Ejemplo: catálogo app v1, db v1. Observado app v2 y other v1. Drift app, missing db y unexpected other. Investigar si otro es dependencia válida no registrada, si fuente de inventario está incompleta, o cambio no autorizado. Si actual asset fuera alcance, detener y proponer actualización formal; no proseguir pruebas sin autorizador. 

En Docker imagen digest y configuración runtime son frescura distinta. Un SBOM describe dependencias según fuente/version, no necesariamente las que se cargan. En Odoo módulos instalados, PostgreSQL versión, código de addon y configuración coherentes; Softland motor antiguo con soporte a verificar. No copiar SBOM privado al repo público.

## Práctica y referencias

Ejercicio: retira un activo y añade versión inesperada. Construir hallazgo de cobertura, no de exploit.

[Fuentes oficiales](referencia/fuentes.md).
