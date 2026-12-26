# 49 · Caso empresarial: ERP, nómina y continuidad de operaciones industriales

**Competencia:** conectar riesgo TI con procesos de negocio de cierre, autorización, pagos e inventario.

«Industria Aula» tiene ERP, nómina, acceso de operadores, gestión de inventarios y transacciones financieras, DB PostgreSQL o SQL Server según sistema. Es caso educativo inspirado en procesos comunes de Odoo/Softland, no evaluación de Indoor/Barca ni de sistemas reales. Incluir dependencias humanas, calendario de pagos, integración bancaria autorizada y proveedores de soporte.

## Escenarios

| Evento | Impacto en proceso | Control objetivo |
|---|---|---|
| indisponibilidad DB al cierre | demora cálculo y pago | BIA, backup verificado, DRP, suplencia |
| datos restaurados a punto anterior al cálculo | pagos incompletos o duplicados | reconciliación de eventos/versiones, autorización |
| exportación nómina visible a rol ajeno | exposición de datos personales | acceso mínimo, segregación, revisión |
| cambio costo/inventario incorrecto | reportabilidad y producción | control cambios, versionado y conciliación |
| admin único no disponible | recuperación se retrasa | documentación protegida, segundo operador competente |

## Ejemplo temporal con fecha de corte

Aula: cálculo final debe comenzar 14:00, completar 16:00, validar y autorizar antes de 17:00. Falla a las 12:00. Aunque un RTO general 4 h termine 16:00, no queda tiempo para cálculo; la ventana crítica requiere objetivo distinto o alternativa, por ejemplo recuperar capacidad mínima antes de 14:00. BIA debe entrevistar proceso, no asumir SLA de TI. Si RPO=30 min y en esa ventana se ingresaron 120 novedades, el equipo necesita reconciliar esas novedades, no simplemente aceptar pérdida temporal de media hora.

El procedimiento de regreso incluye verificar integridad de base, período/empresa, cálculo, totales, diferencias de transacciones, estado de archivos generados y autorización separada. Una alerta «base online» no prueba nómina correcta. Evitar generar pagos o enviar datos durante prácticas; el módulo 27 incluye guías de restore de referencia, no tocar bases reales.

## Evidencia gerencial

Riesgos de nómina pueden agregarse a continuidad operativa y obligaciones; no se debe monetizar efectos sobre trabajadores como único criterio. Tablero: actividades con BIA revisado, RTO/RPO demostrados en entorno autorizado, suplencias verificadas, pruebas de reconciliación, riesgos críticos y acciones. Cuando el dato es desconocido, escalar. Presupuesto y operación manual no son solución si deterioran segregación o confidencialidad.

**Práctica:** diseña dos BIA, mes ordinario y cierre; agrega una restricción de integridad no monetizable. Calcula duración de restore y validación con grafo; añade una revisión de pagos por rol, sin conexión a sistema de nómina real.
