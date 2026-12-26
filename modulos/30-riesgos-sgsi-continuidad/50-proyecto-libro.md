# 50 · Proyecto final: un SGSI y programa de riesgo y continuidad desde cero

**Competencia:** integrar todos los resultados del libro en un expediente que pueda revisarse y defenderse ante dirección ficticia.

Este proyecto no requiere certificaciones ni servicios reales. Trabaja con empresa inventada que opera un portal documental, asistente RAG y ERP interno. La dirección establece objetivos, un límite cuantitativo hipotético, restricciones de separación y recuperación, y presupuesto. El repositorio incluye [caso](fixtures/caso.json), [integrador](codigo/integrador.py), plantillas de aula, laboratorios y evaluación. El resultado no es un programa desplegable: demuestra cálculos, validaciones y un método de toma de decisiones.

## Entregables y secuencia

| Fase | Entregables | Criterio de calidad |
|---|---|---|
| 1. contexto | alcance, partes, activos, RACI y dependencias | objetivos y límites claros |
| 2. riesgo | escenarios, matriz, riesgos actuales y objetivo | hechos separados de hipótesis |
| 3. cuantificación | modelo frecuencia/severidad, simulación, ES/excedencia, sensibilidad | reproducible y unidades |
| 4. tratamiento | opciones, costo, restricciones, registro/aceptación | no aprobar desconocidos críticos |
| 5. SGSI | política, SoA local, control y evidencia | trazabilidad, sin falsa certificación |
| 6. continuidad | BIA, RTO/RPO/MBCO, DAG/backlog, BCP/DRP | recuperación integral, alternativa |
| 7. proveedores | criticidad, shared responsibility, revisión/salida | evidencias y pendientes |
| 8. evaluación | KRI, auditoría de aula, AAR, revisión dirección | decisión HOLD/candidata fundada |

## Ejercicios de decisión

1. Dirección propone comprar redundancia en mismo proveedor. Explica cómo cambia dependencia, y qué escenarios quedan sin tratar.
2. La simulación da excedencia cerca de límite. Presenta intervalo de error, sensibilidad y restricción cualitativa.
3. Control crítico de separación es UNKNOWN. Aunque beneficie actuar rápido, la decisión de autorización permanece HOLD hasta prueba válida.
4. RTO se cumple a nivel DB pero inconsistencia de objetos. Clasifica restore según contrato integral.
5. Un proveedor muestra certificado pero no evidencia de servicio/región. No asumas aplicabilidad; prepara solicitud.
6. La dirección pide certificar por tener SoA. Explica diferencia entre preparación, conformidad y certificación externa.

## Defensa y evaluación

Entrega informe de 2 páginas para gerencia más anexos técnicos. Debe mostrar decisiones requeridas, monto y cola hipotéticos, impactos no monetarios, status de evidencia, acciones y recursos. Un segundo lector debe poder reproducir cifras con semilla/versiones y detectar límites. Usa la [evaluación](evaluacion.md) antes de revisar soluciones y el [gate](codigo/gate.py). La decisión del caso queda pendiente intencionalmente: resultado de aula no habilita producción.

El siguiente módulo (31, planificado) aborda legislación chilena y privacidad de manera separada. No deduzcas obligaciones específicas ni certificación de los ejercicios actuales.
