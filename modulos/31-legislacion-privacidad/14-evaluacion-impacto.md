# 14 · Evaluación de impacto en protección de datos (EIPD/DPIA)

Una EIPD no es un certificado ni una planilla de riesgos de TI. Se centra en el daño o afectación a personas: exclusión, discriminación, pérdida de control, suplantación, exposición, errores o decisiones sin recurso. Puede existir alta disponibilidad de un sistema que vulnera la privacidad.

La reforma futura contempla en el art. 15 ter evaluación previa en tratamientos probablemente de alto riesgo; explicita supuestos como evaluación automatizada sistemática y exhaustiva con efectos jurídicos o significativos, tratamientos masivos o a gran escala, vigilancia sistemática de zonas públicas y ciertos usos de datos sensibles/especiales. Leer el artículo y las instrucciones futuras de la Agencia; una lista interna de condiciones no sustituye el análisis.

## Método reproducible

1. Dibujar flujo de datos, categorías, escala, interesados, terceros y destinos.
2. Describir finalidad y fuente de licitud candidata; consultar al responsable jurídico.
3. Probar necesidad y proporcionalidad: ¿qué alternativa menos invasiva consigue el objetivo?
4. Escenarios de daño: quién, qué derecho, mecanismo, severidad y plausibilidad.
5. Diseñar medidas verificables; identificar riesgo restante y dueño.
6. Emitir decisión previa al despliegue; escalar si persiste alto riesgo; revisar ante cambio de modelo, datos, propósito o proveedor.

Ejemplo Deepquery: indexar todos los expedientes laborales puede mezclar salud, contratos, evaluación de desempeño y sanciones. Alternativa: colecciones por unidad, exclusión de salud, ACL documental efectiva, respuestas limitadas al propósito y evaluación negativa por perfil. Calificar riesgo residual no es autorización: comprobar efectos sobre titulares. Si un asistente recomienda despidos, evaluar automatización, supervisión humana real, explicabilidad y vías de impugnación; no basta un botón humano que aprueba siempre.

En [L13](laboratorios/L13-impacto.md) un indicador encuentra disparadores y deja los desconocidos abiertos. La [plantilla EIPD](plantillas/07-eipd.csv) registra la trazabilidad entre riesgo y prueba. Fuente [R929, art. 15 ter](referencia/fuentes.md#r929).
