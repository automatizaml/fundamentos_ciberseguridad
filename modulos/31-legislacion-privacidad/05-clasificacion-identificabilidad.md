# 05 · Datos personales, sensibles, seudónimos y metadatos

**Objetivo:** clasificar información según identificabilidad, contexto y consecuencias, no según extensión del archivo.

Un dato personal concierne a una persona natural identificada o identificable. Un identificador indirecto combinado con empresa, fecha o cargo puede identificar a alguien. Una empresa como persona jurídica no es titular de dato personal por su sola razón social; el correo nominativo de una persona relacionada sí puede serlo. Un RUT de persona natural, dirección, firma, IP en determinados contextos, sueldo, licencia médica, historial de consultas y evento de acceso requieren análisis. No todo dato es jurídicamente sensible; confidencialidad empresarial y categoría legal son ejes diferentes.

| Campo ficticio | Riesgo de identificación | Tratamiento |
|---|---|---|
| trabajador_A | pseudónimo si existe tabla de vínculo | seguir protegiendo |
| remuneración y cargo | identifica por combinación en equipo pequeño | mínimo acceso y agregación |
| diagnóstico médico | dato sensible | régimen reforzado, evitar recolección innecesaria |
| hash de documento | puede vincularse con titular/contexto | tratar según uso, no declarar anónimo |
| embedding | representación derivada, puede facilitar inferencia | mismo análisis de finalidad/acceso |
| total mensual global sin identificables | posible agregado anónimo | validar reidentificación y tamaño |

El expediente digital contiene más datos que el PDF: IP, agente de usuario, fecha, tenant, versión, correo, identificador de solicitud, logs de entrega y auditoría. No registrar en claro OTP, magic links, tokens, contenido íntegro de solicitudes o trazas de prompts por mera comodidad. El dato puede estar en una URL, caché, observabilidad, archivo temporal, identificador externo o índice vectorial. Existe riesgo de exposición aunque DB principal esté segura.

## Identificabilidad y clasificación operativa

Define tres categorías de aula: no personal demostrado, personal, sensible/especial/REVISAR. La clasificación legal depende de definiciones vigentes; no todos los metadatos de firma son biométricos. Una imagen de firma puede identificar y merece protección; biometría requiere análisis del tratamiento técnico y finalidad de identificación. Quitar nombre no basta: si se conserva clave o un conjunto único de atributos, sigue identificado/identificable. El riesgo de reidentificar cambia cuando aparecen fuentes adicionales.

## Ejercicio

Dibuja los derivados de un contrato: objeto PDF, texto OCR, embeddings, caché consulta, exportación, log, backup. Para cada uno, marca rol, titular, accesibilidad y retención. [L03](laboratorios/L03-clasificacion.md) clasifica campos predefinidos y devuelve REVIEW ante desconocidos; no clasifica datos reales ni automatiza decisiones jurídicas. [R927](referencia/fuentes.md#r927), [R929](referencia/fuentes.md#r929).
