# 24. De observaciones a hipótesis refutables

[Índice](README.md) · [Código relacionado](codigo/hipotesis.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Investigación rigurosa distingue observación, inferencia y conclusión. Hipótesis requiere criterio que podría refutarla. Para una alerta de acceso denegado: H1 bug de flujo móvil (suben DENIED tras nueva versión, mismo reason code); H2 intento no autorizado (contexto y patrón incompatibles); H3 expiración normal (vigencia). Ninguna es confirmada con log único. Para FIM de configuración: despliegue autorizado vs cambio imprevisto. Un ticket presente ayuda pero no prueba que bytes correspondan exactamente a deploy. Buscar evidencia independiente, documentar contradicciones.

Modelo assess enumera criterios requeridos y estados SUPPORT, CONTRADICT, UNKNOWN. Si alguno contradice→REVIEW_CONTRADICTION; todos support→SUPPORTED_CANDIDATE; si faltante→INSUFFICIENT. No calcula probabilidad ni puntuación de actor. Cuidado con evidencia dependiente: dos logs del mismo productor reenviados no son corroboraciones independientes. Separar fuente original, aviso SIEM y copia. Evaluar sesgo de sólo mirar alertas y no operaciones normales, datos tardíos o cambios del detector. Alternativa "actividad desconocida" mantiene prudencia cuando fuentes insuficientes.

Ejercicio: deny observado SUPPORT, acceso efectivo UNKNOWN, ticket CONTRADICT de hipótesis cambio autorizado. Documentar condición que permitiría investigar y qué se excluye por privacidad. Una respuesta de alto impacto puede requerirse antes de confirmación si riesgo urgente, pero decisión por autoridad y riesgo, no falsificar certeza.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con hipotesis.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
