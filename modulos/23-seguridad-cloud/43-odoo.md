# Lección 43 — Caso Odoo, nómina y multicompañía: VM/DB/filestore y continuidad

[Índice](README.md) · [Anterior](42-deepquery.md) · [Siguiente](44-migracion.md)

~~~text
HTTPS edge -> Odoo web/workers (private)
             -> Postgres private con rol dedicado
             -> filestore y addons versionados
gestión: SSH/overlay aprobado + consola
DR: copia DB+filestore+versión addon + config/clave custodiada
~~~
Para Odoo multicompañía o sistema de nómina, cliente/compañía es frontera de aplicación y RLS/control de acceso, no cuenta cloud por sí sola. DB y filestore en dominio consistente; VM/Compose no protege un acceso indebido de rol PostgreSQL. Proxy no directo DB, filestore no público, backups cifrados y copias separadas. Evita credenciales de administrador DB en configuración compartida. Asigna roles de migración separados del runtime y cierre de acceso temporal. Para integración BI/analytics, export mínimo usando API/conector autorizado, controlar destino y minimización/retención (datos de salarios son sensibles en contexto laboral). No usar datos reales en aula.

Si se migra de VPS a otro proveedor, inventario de versión Odoo/módulos, DB, filestore, certificados, DNS, mails y tareas; recuperar en clon aislado y revisar alcance, consistencia, permisos multiempresa, transacciones y reportes. Evitar que cron/email/webhooks operen en clone sin autorización. Prueba cambio de DNS/cutover sólo tras retest, planifica caché TTL, escribe una única primaria tras corte para no divergir. Rollback a VM anterior no acepta si ya se escribieron datos en nueva sin reconciliación. Define puntos de decisión y owner. Para Softland SQL Server consulta respaldo nativo de versión soportada y no copiar archivos vivos; no aplicable prueba SQLite como demostración SQL Server.

El script restore ejemplifica DB de referencia y documento hash, no Odoo, SQL Server ni PostgreSQL reales. Criterios de staging: servicio disponible, rol y ACL, filestore correcto, DB no publicada, copia recuperada bajo RPO/RTO y continuidad de admin.

## Práctica y evidencia

- [Laboratorio 29: restore](laboratorios/29-restore.md) · [Código](codigo/restore.py)
- [Laboratorio 28: continuidad](laboratorios/28-continuidad.md) · [Código](codigo/continuidad.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R619, R675, R679 en el [catálogo de fuentes](../../docs/referencias.md).
