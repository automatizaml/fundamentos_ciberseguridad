# Lección 43 — Caso Odoo, nómina y Softland: endpoints, cambios administrativos y continuidad

[Índice](README.md) · [Anterior](42-deepquery.md) · [Siguiente](44-arquitectura.md)

## Desarrollo técnico

En Odoo y SQL/Softland, datos laborales y financieros requieren minimización. Señales: acceso admin fuera ticket, cambios de rol multiempresa, alteración configuración, falla de backup/restore, servicio cron inesperado, telemetría ausente, modificación de paquete no conciliada, inicio de sesión que requiere revisión. No registrar nómina, RUT, salario, consulta SQL o contenido de adjuntos; usar resultado agregado e IDs opacos en backend autorizado. Inventario de host, DB, worker, filestore, dependencia y entorno; verificación de versión y soporte en sistemas Windows Server antiguos. No asumir compatibilidad EDR ni reemplazar SQL Server 2012 por un agente; evaluar riesgo y plan de actualización, backups y soporte. M23/24 cubren continuidad y monitoreo.

baseline.py detecta missing agent/extra helper/changed api. En ERP, cambio puede despliegue válido; comparar manifest release, ticket y ventana. Relevancia de CVSS/KEV/EPSS sólo tras confirmación versión/config y exposición. Ante alerta EDR de archivo, no cuarentena automática de binario crítico sin autorización; evaluar impacto de cierre de turno, nómina, integridad y recuperación. Propone control, responsable DBA/owner, continuidad y prueba restauración. Correlaciona identidad, host y aplicación sin cruzar compañías. SOC no lee base laboral indiscriminadamente. Para pequeñas empresas, asignar horarios y canal de escalamiento, responsable de recuperación y contacto soporte. Caso ficticio; sin datos de Indoor/Barca.

## Práctica y evidencia

- [Laboratorio 11: baseline](laboratorios/11-baseline.md) · [Código](codigo/baseline.py)
- [Laboratorio 23: vuln](laboratorios/23-vuln.md) · [Código](codigo/vuln.py)
- [Laboratorio 30: segmentacion](laboratorios/30-segmentacion.md) · [Código](codigo/segmentacion.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R756, R772, R785 en el [catálogo de fuentes](../../docs/referencias.md).
