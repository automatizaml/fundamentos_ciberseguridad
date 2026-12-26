# 36. Comunicación, escalamiento y hechos verificables

[Índice](README.md) · [Código relacionado](codigo/comunicacion.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

La comunicación durante incidente necesita claridad sin especular. Parte interno: caso, hora de conocimiento, alcance confirmado y posible, hechos con evidencia, impacto observado, hipótesis y desconocidos, acciones propuestas/realizadas, decisiones requeridas, próxima actualización y owner. No enviar datos sensibles a lista amplia; canal aprobado, destinatarios need-to-know, preservación de comunicaciones. No dar garantías de ausencia de fuga sin datos; "no hemos observado evidencia en las fuentes disponibles" indica limitación, no prueba negativa universal.

El modelo summarize exige evidence para cada hecho, separa hipótesis, unknowns y acciones propuestas. Estado DRAFT_REVIEW, nunca envía mensaje. Ejemplo: "observamos una denegación registrada por API" referencia e1; "no sabemos si ruta alternativa fue accesible", hipótesis, no afirmar atacante. Actualización después de revisión. Clientes pueden requerir notificaciones contractuales; legales las determina responsable competente, no script. 

Chile Ley 21.663 y Decreto 295 establecen deberes para instituciones alcanzadas por ley y condiciones de impacto significativo. No concluir automáticamente que un SaaS particular es o no sujeto; consultar clasificación, designación OIV, contrato, regulación sectorial y asesoría. Ver guía N con fuentes oficiales. Registrar momento de conocimiento y decisión de reporte, no esperar certeza total si obligación se activa. En aula no enviar reporte real. Plazos internos parametrizados no son asesoría legal.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con comunicacion.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R862 — [Chile Ley 21.663 art. 9](https://www.bcn.cl/leychile/Navegar?idNorma=1202434&idParte=10496172). Deberes sujetos a aplicabilidad.
- R863 — [Chile Decreto 295 de 2025](https://www.bcn.cl/leychile/Navegar?idNorma=1211466&idParte=10539243&idVersion=). Reglamento reporte de incidentes.
- R864 — [ANCI importancia de reportar](https://anci.gob.cl/noticias/la-importancia-de-reportar/). Orientación oficial y canal.
