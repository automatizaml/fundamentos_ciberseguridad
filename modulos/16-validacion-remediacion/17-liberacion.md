# 16.17 — Liberación, despliegue y criterios de reversión

[Índice](README.md) · [Laboratorio P](laboratorios/P-cambio.md)

**Objetivo:** transformar resultados de pruebas en una propuesta de cambio controlada, sin confundirla con aprobación.

Una corrección puede reducir un riesgo de seguridad pero aumentar interrupciones o incompatibilidad. Un proceso disciplinado conserva dos identidades: artefacto validado y candidato a liberar. Si difieren, aun por una reconstrucción de la imagen, la evidencia anterior no prueba automáticamente el candidato. Deben considerarse el contenido, dependencias, variables de configuración y procedencia del build. En cambio.py usamos identificadores simbólicos para representar esta comparación; no se crea ni despliega un artefacto real.

El programa exige cinco controles: retest, regresión, restore, revisión y monitoreo. Una lista incompleta no es pase. Si revisión de artefacto no coincide se detiene. Una excepción de negocio activa revisión humana; no autoriza automáticamente. Un resultado FALLA bloquea la liberación y un estado diferente de PASA queda pendiente. Todos los controles pasados dan CANDIDATO_A_APROBACION, no DESPLEGADO.

## Diseñar criterios antes del cambio

Un plan de cambio debe indicar objetivo, causa raíz, alcance, artefacto candidato, dependencias, ventana, responsables, controles de aceptación, impacto esperado, indicadores de reversión y cómo recuperar. Para un SaaS de documentos, ejemplos de indicadores: errores de lectura legítima, inconsistencias de estado o de auditoría, latencia del flujo de aprobación, divergencias de versiones, separación entre tenants. Definir el umbral y horizonte con datos de baseline y requisitos de negocio antes de liberar; no inventar umbrales universales.

La técnica de liberación progresiva reduce ámbito de verificación inicial pero no elimina riesgos. No exponer una versión de laboratorio a Internet. Si existe una mitigación temporal, como deshabilitar una funcionalidad, no marcar como corregida la causa raíz; registrar su duración, propietario y condiciones de revisión. En una restauración, elegir procedimiento que no pierda cambios legítimos más allá del objetivo autorizado.

## Informes distintos para públicos distintos

El responsable técnico necesita referencia exacta al contrato, a la función corregida, a pruebas y límites. El dueño de negocio necesita saber qué propiedad falló, impacto potencial, estado actual, decisión solicitada, mitigación, dependencia, fecha y riesgo residual. No publicar detalles de un activo real ni datos de personas en un repositorio público. La evidencia de aula usa únicamente identificadores sintéticos.

**Actividad:** llena la plantilla de cambio para el ejemplo lab-v2. Declara la revisión "PASA" como una hipótesis de ejercicio, no una aprobación real. Cambia el artefacto candidato y prueba el gate; justifica por qué debe repetirse una validación. Explica por qué la demostración de retest no autoriza cerrar una vulnerabilidad real.

Referencias: R255, R251, R256.
