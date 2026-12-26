# Guía de campo · Implementar un SGSI pequeño y operativo

Objetivo: una ruta reproducible de preparación, no una receta universal, certificación o garantía. Usar versiones oficiales licenciadas de ISO/IEC 27001, 27002 y referencias aplicables. Los plazos siguientes son ilustrativos para una pyme ficticia y dependen de complejidad, personas y alcance.

## Fase 0 — mandato y alcance

Reunión de 60–90 min: dueño del negocio explica servicios, clientes, información y dependencias, dirección define autoridad, objetivo y recursos. Separar alcance operativo y alcance de futuro certificado. Definir qué información no puede salir de entorno protegido. Resultado: alcance versionado con interfaces, responsables, calendario, requisitos a verificar y huecos. Salida bloqueada si no hay dueño o no se puede explicar frontera. No escribir política genérica antes de conocer servicio.

## Fase 1 — diagnóstico, método, escenarios (semanas 1–3 hipotéticas)

1. Inventariar procesos e información, fuentes, activos de soporte, proveedores y accesos.
2. Mapear DFD, dependencias, dominios de fallo y tiempos críticos.
3. Realizar talleres por proceso. Formular riesgos causa–evento–efecto, distinguir hallazgos técnicos y señales.
4. Acordar escalas, horizonte, límites, autoridad y estilo de evidencia. Identificar requisitos no negociables.
5. Evaluar cualitativamente; seleccionar escenarios cuantitativos por decisión/costo/cola.
6. Levantar BIA de actividades críticas y calendarios; asignar revisores.

Entregables: [alcance](../plantillas/01-alcance.csv), [activos](../plantillas/03-activos.csv), [registro](../plantillas/04-riesgos.csv), [BIA](../plantillas/08-bia.csv). Check: si se agrega proveedor al mapa, ¿aparece riesgo y dueño? Si los datos de incidentes carecen de cobertura, ¿modelo informa incertidumbre? No cerrar diagnóstico sin registrar pendientes.

## Fase 2 — tratamiento y programa de controles (semanas 4–6)

Por escenario, comparar opciones, costos, restricciones y riesgo objetivo. Seleccionar controles necesarios, revisar catálogo de referencia completo autorizado y documentar justificaciones/estado. Asignar control owner y contrato de prueba. La SoA no es el listado de tareas ni el registro de riesgo. Vincular los tres. Diseñar política proporcional al negocio. Priorizar acciones no negociables y cambios de alto valor. Preparar procedimientos y suplencias.

Ejemplo: R01 crítico de aislamiento → control de autorización por objeto → pruebas negativas de aula y staging representativo → criterio de aprobación → responsable de app → retest ante cambios. No completar con «instalado» únicamente. Si se usa proveedor, revisar responsabilidad. 

## Fase 3 — operar y producir evidencia (semanas 7–10 y continuo)

Ejecutar operaciones autorizadas. Registrar cambios, revisiones acceso, backup y restore, formación, proveedores, incidentes y decisiones. Elegir métricas útiles y cobertura. Probar continuidad en staging propio antes de ejercicios más complejos, incluir datos ficticios. Medir RTO desde interrupción y RPO consistente; no habilitar servicio si falla criterio crítico. Registrar oportunidades, excepciones con fecha y revisión. Los controles deben tener tiempo para operar y ser medidos: la duración no la fija este libro.

## Fase 4 — evaluar y corregir (semanas 11–13 hipotéticas)

Auditoría interna con criterios aplicables, evidencia y metodología 29. Separar auditor de operador cuando sea viable. Tratar hallazgos y comprobar retest. Preparar revisión gerencial con riesgo, cobertura, recursos, continuidad y decisiones. Reabrir riesgos si evidencia falla. Si dirección requiere certificación, verificar con organismo competente proceso, alcance y criterios; este plan no pronostica certificación ni fecha de resultado.

## Rutina continua

| Cadencia ilustrativa | Acción | Evidencia |
|---|---|---|
| cada cambio relevante | reevaluar escenarios, pruebas, inventario y continuidad | ticket aprobado, retest |
| mensual | revisar riesgo fuera de límite, métricas y excepciones | informe de cobertura |
| trimestral | revisar proveedores críticos y pruebas de restauración según plan | expediente y acciones |
| según programa/aprobación | auditoría interna, ejercicios y revisión dirección | informe y decisiones |
| ante incidente | respuesta, causa, riesgo y mejora | registro protegido |

La frecuencia debe surgir de necesidades, contexto y requisito aplicable. Una auditoría anual no sustituye revisión de cambio material. El objetivo es mantener gobernanza y evidencia que permitan decisiones, no maximizar número de documentos.
