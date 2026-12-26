# 36 · Riesgo de terceros, cadena de suministro, contratos y estrategia de salida

**Competencia:** gestionar exposición asociada a proveedores antes, durante y después de la relación.

Contratar hosting, correo, firma, identidad, backups y LLM no elimina responsabilidad de la organización sobre su servicio. La compartición de responsabilidades depende de modelo del servicio y contrato; el proveedor puede operar hardware, pero el cliente administra datos, configuración y permisos. El módulo 23 describe cloud. El riesgo de terceros incluye su cadena de subproveedores, continuidad, cambios, acceso a datos, concentración y posibilidad de salida.

## Ciclo de evaluación

1. Clasificar servicio según datos, privilegios, criticidad BIA, sustitución y dependencia.
2. Identificar qué se delega y qué permanece bajo control.
3. Solicitar evidencia apropiada: descripción de alcance, certificaciones válidas con límites, reportes, pruebas, incidentes y continuidad, medidas de seguridad.
4. Evaluar términos (SLA, recuperación, soporte, tratamiento de datos, notificación, subcontratación, salida, eliminación), con revisión competente.
5. Aprobar, establecer acciones compensatorias, responsable y revisión.
6. Monitorear cambios y preparar estrategia de salida; probar exportación/reconciliación autorizada y eliminación según requisitos.

Un certificado de proveedor no certifica tu servicio ni todos sus productos/regiones. Un SLA de 99,9% puede permitir ~43,2 min de indisponibilidad en mes de 30 días bajo medición continua, pero exclusiones, ventanas, definición de disponibilidad y remedios contractuales importan. Crédito de servicio no equivale a pérdida recuperada; RTO/RPO necesitan pruebas y acuerdos específicos.

## Matriz de responsabilidades ficticia

| Control | Proveedor VPS | Operador SaaS | Evidencia |
|---|---|---|---|
| seguridad física | opera plataforma | evalúa proveedor | alcance informe |
| actualización SO huésped | según servicio | en VPS no gestionado, operador | inventario/patch |
| aislamiento tenant de app | no por defecto | diseña y prueba | prueba negativa |
| backup de datos/coherencia | ofrece capacidad si contratado | diseña, restaura | ensayo |
| salida | exporta capacidad acordada | recupera/reconcilia | prueba de portabilidad |

Una evaluación puede usar una matriz ponderada para triage: pesos documentados, niveles de evidencia, criterios obligatorios independientes. UNKNOWN no se transforma a puntaje cero o a aprobación; dispara revisión. Si hay prohibición contractual válida de compartir ciertos datos, un promedio alto no la compensa. Revisa concentración: dos proveedores con infraestructura común oculta pueden no dar redundancia real.

**Práctica:** [terceros](laboratorios/L30-terceros.md) y [plantilla](plantillas/14-terceros.csv). Incluye proveedor ficticio con puntuación alta y cláusula crítica desconocida. Diseña plan de salida con formato de exportación, costos, tiempo, prueba y responsabilidad. Fuentes [NIST SP 800-161 Rev.1 actualización](referencia/fuentes.md#r925).
