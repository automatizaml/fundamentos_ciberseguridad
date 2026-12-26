# 33. Caso Odoo y Softland: auditoría de ERP y datos laborales

[Índice](README.md)

**Objetivo: evaluar acceso y continuidad con datos sensibles ficticios.**

## Desarrollo

Odoo multiempresa: roles, reglas de registro, acceso de usuario a compañías, permisos de módulos, archivo adjunto y reporte. No basta que UI oculte menú: acceso servidor debe respetar alcance. Comparar stock/costeo y documentos de período ficticio, no datos reales. Restauración DB/filestore con versión/módulos y jobs/SMTP aislados.

Softland SQL Server: versión/soporte, método de backup nativo, recovery model y cadena, logs de jobs, acceso de DBA, restauración nueva y CHECKDB, reporte por compañía y conciliación. No usar base de nómina productiva; no detach/attach ni cambiar estado en curso. Confirmar fabricante y DBA para compatibilidad. M27 guía de referencia.

Privacidad: minimizar datos de personas y compensaciones; pruebas con filas fabricadas. Informe agrega por compañía y rol, evidencias privadas. No etiquetar incumplimiento legal sin aplicabilidad revisada por responsable jurídico. 

## Práctica y referencias

Ejercicio: diseñar tres casos positivos/negativos de compañía y restore, y un hallazgo potencial de falta de evidencia. Referencias CIS v8.1, M27–28.

[Fuentes oficiales](referencia/fuentes.md).
