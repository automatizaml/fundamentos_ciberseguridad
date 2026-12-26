# 03. Clasificación por impacto, confianza y visibilidad

[Índice](README.md) · [Código relacionado](codigo/triage.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Prioridad no es severidad de una regla ni probabilidad de compromiso sin evidencia. Impacto: funciones y datos afectados, radio de clientes, disponibilidad y efectos legales/contractuales. Confianza: confirmado, creíble, débil o desconocido. Visibilidad: conocida o brecha. Un activo crítico con señal creíble merece triage rápido aunque no esté confirmado; ausencia de señal con sensor ciego no tranquiliza. Un evento débil con impacto desconocido requiere aclaración, no archivarlo por level bajo.

Modelo: critical+credible/confirmed → P1; high/unknown o confirmed → P2; credible otros → P3; resto P4. Es una política ilustrativa, no estándar NIST. Status INCIDENT sólo si quien proporciona confidence confirmó según criterios definidos; el modelo no demuestra confirmación. Nivel P1 requiere alerta de gestión y siguiente decisión, no aislamiento automático. Ejemplo: acceso cruzado tenant reportado por cliente: impacto crítico posible, evidencia inicial creíble, visibilidad gap; priorizar, proteger alcance y verificar hechos. Retry OTP legítimo: quizá bajo impacto, señal débil, investigar UX sin revelar OTP.

Clasificar revisando: qué sabemos, fuente, cuándo ocurrió y fue recibido, quién opera, alcance confirmado/posible, datos afectados y fuente ausente. Distinguir impacto SEVERO de urgencia temporal. Si dudas, elevar temporalmente y documentar próximo plazo. Conservar versiones de prioridad y motivo, no cambiar retroactivamente. Prueba negativa: valor fuera del dominio falla y unknown nunca se convierte automáticamente en incidente.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con triage.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
