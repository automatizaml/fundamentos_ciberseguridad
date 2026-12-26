# 01. Respuesta a incidentes: de señal a recuperación

[Índice](README.md) · [Código relacionado](codigo/triage.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Un SOC observa; la respuesta convierte una observación en una decisión coordinada que reduce daño y restaura capacidad. El módulo 26 produjo señales y permitió diagnosticar pérdida. Aquí se estudia qué hacer cuando una señal importa. Evento, alerta, caso e incidente son estados de conocimiento distintos. Una denegación de autorización no es exfiltración. Una alerta de FIM indica cambio, no autoría. Un backup fallido no demuestra compromiso. **Respuesta a incidentes** debe intervenir con proporcionalidad y evidencia, no con automatismos indiscriminados.

NIST SP 800-61 revisión 3 (2025) sustituye revisión 2 e integra las funciones CSF 2.0. Gobernar, identificar y proteger incluyen preparación; detectar, responder y recuperar se conectan en el trabajo de respuesta. Mejora continua atraviesa todo. El ciclo clásico preparación, detección/análisis, contención, erradicación, recuperación y lecciones sigue útil como lenguaje operativo, pero no confundir con representación exacta de r3 ni asumir fases lineales. Puede aparecer evidencia nueva durante recuperación y reabrirse investigación.

~~~mermaid
flowchart LR
 G[Preparar y gobernar] --> D[Detectar y validar]
 D --> R[Responder y contener]
 R --> C[Recuperar]
 C --> M[Monitorear]
 M --> L[Mejorar]
 L --> G
 M -->|nueva evidencia| D
~~~

Escenario: Firmatraza tiene alertas de denegación y cambio de configuración; posible bug posterior a release. La prioridad depende alcance, impacto, incertidumbre y continuidad; no atribuir intención todavía. Preservar evidencia mínima, nombrar dueño, acordar siguiente decisión, separar servicio afectado de evidencia. El caso integrador usa datos ficticios y conserva recovery HOLD pese a éxito de SQLite.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con triage.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R838 — [NIST Incident Response project](https://csrc.nist.gov/projects/incident-response). Ciclo de vida y actualización de referencia.
