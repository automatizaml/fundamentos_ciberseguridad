# 47 · Caso empresarial: SaaS de firma electrónica y gestión documental

**Competencia:** aplicar el proceso completo a un servicio inspirado en un producto documental, sin evaluar infraestructura real.

Considera una empresa inventada, «Documentos Aula», con tenants, operadores, usuarios finales, DB relacional, almacenamiento de PDFs, API, proveedor correo/OTP, identidad soporte y evidencia. No contiene configuración, contratos, datos ni situación de Firmatraza; se inspira en funciones típicas. Objetivos: firma del documento correcto por persona autorizada, separación, trazabilidad y entrega de evidencia, operación mínima dentro de ventana. La seguridad no acredita por sí sola validez jurídica; el módulo 31 tratará normativa.

## Riesgos y tratamiento

| ID | Evento | Impacto | Control candidato | Evidencia |
|---|---|---|---|---|
| D01 | asociación incorrecta actor/documento/tenant | exposición e invalidez operativa | autorización explícita, pruebas de todas las rutas | positivo/negativo y revisión cambios |
| D02 | copia DB/objetos inconsistente | evidencia incompleta | punto consistente, manifiesto y restore | ensayo integral |
| D03 | retraso de correo | usuarios no completan flujo | cola idempotente, seguimiento y alternativa aprobada | casos de reanudación y expiración |
| D04 | permiso privilegiado obsoleto | acceso indebido | altas/bajas, MFA según diseño, revisión | fixture y evidencia de operación |
| D05 | falla proveedor de infraestructura | indisponibilidad | backup separado, DRP y suplencia | ejercicio representativo |

D01 tiene restricción de separación no negociable. No aprobar por ALE. D02 se analiza con RPO 15 min y RTO 4 h ficticios, incluyendo DB+objetos+evidencia; no basta backup DB. D03 considera idempotencia y flujo de reanudación; comportamiento de OTP/magic link no se declara automáticamente conforme. Se debe threat-model y probar límites de intención, identidad, expiración, replay y vinculación según diseño del módulo 20. 

## BIA y pérdida ilustrativa

Llegan 100 documentos/h, se interrumpe 4 h, se acumulan 400. Capacidad de recuperación 200/h: 4 h adicionales para vaciar. Si plazo máximo 8 h desde falla, sin margen; requiere capacidad mayor, activación anticipada o segmentación aprobada. Costos: respuesta directa, horas de validación, margen de transacciones no recuperables, compromisos contractuales hipotéticos. Frecuencia de caída y severidad se estiman con rangos; simula probabilidad de exceder límite solo si modelo validado. La latencia de firma no equivale a tiempo de recuperación.

## Expediente de implementación

- contexto, DFD y dueño de servicio;
- registro de riesgos, política de tratamiento y SoA local;
- contrato de autorización y de restore, métricas por población;
- BIA, plan de contingencia con modo mínimo seguro;
- verificación de proveedor, responsabilidades, contacto y salida;
- retest, revisión y decisión de dirección.

**Práctica:** [proyecto](50-proyecto-libro.md). Usa valores del caso JSON, no los del sistema real. Cambia RPO y capacidad y describe cómo se alteran tratamiento, SoA y gate. Para implementar realmente se requiere inventario real protegido, autorización y pruebas separadas.
