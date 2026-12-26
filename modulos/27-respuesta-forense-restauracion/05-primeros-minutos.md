# 05. Primeros minutos: estabilizar, preservar y escalar

[Índice](README.md) · [Código relacionado](codigo/plazos.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Prioridad inicial: proteger personas y servicios críticos, informar al dueño, delimitar el incidente y preservar evidencia que se perdería por cambios. El orden no es fórmula universal. No reiniciar servidor, borrar archivos, bloquear todo tráfico ni rotar todas las claves sin conocer impacto, salvo procedimiento de emergencia autorizado y evaluación de seguridad. Tampoco retrasar contención necesaria sólo por buscar evidencia perfecta. La decisión equilibra daño en curso, volatilidad, continuidad y autoridad; documentarla.

En la detección inicial: registrar hora observada y hora de conocimiento, señal, fuente, asset y alcance; nombrar incident lead; validar con fuente independiente sin ampliar permisos; confirmar canal de comunicación; considerar preservación remota de logs mínimos y custodio; identificar riesgos de pérdida y autorizaciones. Evitar usar correo afectado para coordinar decisiones sensibles. Formular: qué se sabe, qué no, siguiente prueba, quién decide y hora estimada de actualización. Para cambios, hay responsable, aprobación, fallback y comprobación de efecto.

Cronómetro: SLA interno debe indicar origen (detección, conocimiento, ack), pausas y objetivo. El laboratorio calcula plazos internos a partir de fecha con zona; no aplica ley ni envía avisos. DUE_REVIEW en frontera no significa incumplimiento legal. Plazos externos requieren matriz de aplicabilidad revisada (ver guía comunicación Chile).

Ejemplo: alerta Firmatraza a 12:00Z, confirmación del owner 12:05Z, ventana interna de actualización 30 minutos desde conocimiento. Registrar ambos tiempos y no inventar "hora de ataque". Hay diferencia entre detectado, conocido, confirmado y recuperado.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con plazos.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R839 — [RFC 3227 (2002)](https://www.rfc-editor.org/info/rfc3227/). Colección y archivo de evidencia; histórico conceptual.
