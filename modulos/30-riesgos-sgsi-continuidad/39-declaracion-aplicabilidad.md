# 39 · Declaración de aplicabilidad (SoA), controles necesarios y justificación

**Competencia:** enlazar tratamiento de riesgos a controles necesarios, comparar con referencia y distinguir estado planificado de implementación.

La declaración de aplicabilidad (Statement of Applicability, SoA) es un elemento central del SGSI. En términos pedagógicos, explicita qué controles resultan necesarios, las razones de inclusión, si se implementan y la justificación de exclusiones de controles de referencia aplicables a la comparación. La organización determina controles necesarios a partir de riesgos y otros requisitos; los compara con el Anexo A de la edición aplicable para evitar omisiones. Puede requerir controles propios adicionales. No se deriva de marcar todos los controles como implementados.

## Ejemplo original: matriz de decisiones, no copia de Anexo A

| ID local | Control | Motivo | Incluido | Estado | Evidencia |
|---|---|---|---|---|---|
| C01 | autorización por tenant | R01 exposición cruzada | sí | probado en fixture | T01 |
| C02 | recuperación consistente | R02 integridad de restore | sí | planificado | no ejecutado |
| C03 | suplencia operativa | R03 dependencia humana | sí | parcial | tabletop |
| C04 | custodia física local de datacenter | proveedor administra centro; verificar responsabilidades | evaluación abierta | UNKNOWN | alcance contrato pendiente |
| C05 | validación de salida IA | riesgo local adicional | sí | diseñado | prueba pendiente |

C04 no se excluye automáticamente porque se contrate cloud: pueden existir obligaciones de evaluación y responsabilidades compartidas. Decisión de exclusión requiere contexto y razón específica, no «no aplica a pymes». Los IDs locales no son IDs ISO; para una SoA formal, usa el catálogo legalmente obtenido de la edición y mapea cada referencia. Los 93 controles de referencia de la edición 2022 se agrupan temáticamente, no se reproducen aquí ni se hace una SoA completa de certificación.

## Relación muchos a muchos

R01 puede requerir C01, revisión de cambios, gestión de identidades, pruebas. C01 puede tratar varios escenarios. Un control puede también surgir de requisito de cliente o diseño de servicio independiente de registro inicial. Usa tabla puente riesgo/control, tratamiento y evidencias; cambia el vínculo cuando evoluciona. Si un riesgo está sin control o decisión de retención justificada, aparece como huérfano. Si un control incluido no tiene evidencia, su estado no puede ser probado. La cobertura de mapeo no demuestra eficacia. 

## Uso real

1. Identificar criterios y riesgos.
2. Determinar tratamiento y controles necesarios.
3. Comparar con referencia completa de versión autorizada.
4. Justificar inclusiones/exclusiones y estado.
5. Registrar dueños, enlaces a evidencias y revisión.
6. Revalidar tras cambios de riesgo/alcance/norma.

**Práctica:** [SoA](laboratorios/L31-soa.md), usa [plantilla](plantillas/15-soa.csv) y [mapeo](plantillas/16-mapeo.csv), encuentra control excluido sin razón, evidencia faltante, riesgo sin vínculo y control propio. Esto es un validador de consistencia, no conformidad.
