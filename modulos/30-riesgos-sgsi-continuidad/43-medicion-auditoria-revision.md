# 43 · Evaluación de desempeño, auditoría interna y revisión por dirección

**Competencia:** distinguir verificación técnica, auditoría del sistema y decisiones de gobierno; integrar módulo 29.

Un SGSI no se mantiene solo con métricas técnicas. Reúne evidencia de objetivos de seguridad, operación de controles, riesgos y tratamientos, incidentes, cambios, proveedores, continuidad y competencia. Se evalúa si el sistema implementado consigue resultados previstos y si sigue siendo adecuado. La auditoría interna evalúa criterios, alcance y evidencia con independencia proporcional; una revisión por dirección toma decisiones sobre recursos, prioridades y cambios.

## Auditoría interna

Programa basado en riesgos, cambios, alcance y resultados previos. Define objetivos, criterios, métodos, frecuencia, participantes, conflictos, población/muestra y reporte. Usa las normas oficiales aplicables: los criterios locales son complementarios. No asignar PASS por mera presencia de documento. Una muestra de tickets prueba esos casos; si se generaliza, documentar selección y limitaciones. Un auditor puede usar entrevista, examen y prueba, pero no accede a sistemas fuera de autorización.

Ejemplo: objetivo «restauración consistente». Criterios internos: RPO 15 min; referencias sin faltantes; prueba negativa tenant; acta de dueño. Observado: DB restaurada 1 h, 3 de 5 referencias, pruebas tenant no ejecutadas. Conclusión no favorable al objetivo, cobertura parcial; no se afirma que backups nunca funcionen. Identificar causa y plan de corrección. Ver [módulo 29](../29-auditoria-controles/README.md).

## Revisión por dirección (agenda propuesta)

- Cambios de contexto, alcance, requisitos y objetivos.
- Riesgos fuera de límite, aceptaciones por vencer y tratamiento.
- Desempeño, cobertura de controles, no conformidades, incidentes y acciones.
- Proveedores, ejercicios de continuidad, recursos y competencias.
- Decisiones: recursos, cambios de alcance/políticas, responsables y fechas, seguimiento.

Una dirección que recibe tableros y no toma decisiones no necesariamente demuestra revisión efectiva. El acta incluye insumos, decisiones y motivos, no reproduce datos sensibles. Separar estado del riesgo de estado de acción. Ejemplo: acción «nuevo backup adquirido» cerrada, riesgo actual aún UNKNOWN hasta ensayo. La salida puede aprobar replanificación y fijar responsable, no convertir UNKNOWN en PASS.

## Práctica

Completa [revisión](plantillas/19-revision-direccion.csv) y [hallazgos](plantillas/20-acciones.csv). Simula reunión de 30 min con un riesgo crítico, un proveedor vencido y presupuesto limitado. Justifica decisión, mitigación temporal y fecha de retest.
