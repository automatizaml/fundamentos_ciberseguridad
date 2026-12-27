# 45 · Arquitectura de referencia para ERP, nómina y BI

ERP/nómina difieren de portal documental por consistencia financiera, integraciones y plazos operacionales. El cálculo tiene período, versión de reglas, entradas, revisión y asiento; cambiar datos maestros no debe cambiar retroactivamente evidencia histórica sin procedimiento. Separar entornos, roles operador revisor aprobador, control de exportaciones, acceso soporte temporal y auditoría.

Odoo/Softland deben evaluarse con sus mecanismos nativos y versiones: bases PostgreSQL/SQL Server, permisos de aplicación, multiempresa, integración API y copias. Un backup consistente requiere motor apropiado, prueba de restauración y dependencias de versión/filestore, llaves y jobs. No copiar archivos MDF o PostgreSQL vivos como única estrategia. Validar restore con conciliación sintética de totales, períodos, movimientos y permisos, no solamente arranque.

BI: data mart separado, ETL con credencial read-only limitada, mapeo tenant/empresa, clasificación de datos, agregación, RLS efectiva en dataset, prueba de drill-down/export y diferencias entre informes, retención/derivados. No usar nómina real en notebooks de prueba. El riesgo a personas y las obligaciones laborales no son equivalentes a riesgo financiero del proveedor.

Para evaluar Odoo real, revisar addons, dependencias, jobs, interfaz y datos con autorización; este proyecto no accede a sistemas reales. Generar diseño y plan con las [plantillas](plantillas/README.md).
