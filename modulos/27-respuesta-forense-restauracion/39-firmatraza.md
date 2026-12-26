# 39. Caso Firmatraza: sesión, firma y evidencia sin PII

[Índice](README.md) · [Código relacionado](codigo/integrador.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Flujo ficticio proxy→API→autorización→documento→evidencia. Alerta de repetidas denegaciones en móvil junto a FIM. Hipótesis H1 problema de reanudación/expiración, H2 cambio autorización no previsto, H3 actividad abusiva. No extraer RUT, OTP, magic link, documento ni firma. Recoger IDs opacos, policy/version, reason_code, outcome y request_id vinculado por backend, timestamp, evidencia de deployment y health. Un DENIED no prueba acceso, allowed de otro evento no prueba fuga sin objeto/tenant y permiso confirmado.

Preservar eventos bajo tenant correcto, dedup y conflicto. El integrador proxy rq1 y app deny rq1 asociación candidata; b mismo rq1 no se une. FIM t12:00:10 no demuestra causalidad; comparar ticket, versión y ventana. Si impacto posible es alto y visibilidad gap, P2/P1 según criterio de negocio, pedir responsable de firma y scope. Contención tabletop: pausar sólo función o identidad afectada si autoridad lo decide y hay rollback; evitar cortar todo correo o base por alerta. Investigar con dataset de staging y tests negativos de acceso cruzado, expiración y reanudación.

Restore: DB de firmas + archivos documentales + referencias probatorias, misma versión/ACL y política, reconciliar operaciones pendientes sin reenviar código ni firmar de nuevo. Backup prueba restore en copia limpia, validar hash documento sintético y dueño; no firmar documento real. Reapertura requiere pruebas funcionales y negativas, monitoreo. Incidente no concluye validez legal de firma.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con integrador.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
