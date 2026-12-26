# 26. Recuperación por objetivos: RPO, RTO y función crítica

[Índice](README.md) · [Código relacionado](codigo/rpo.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

RPO es pérdida de datos aceptable en tiempo, objetivo de negocio; RTO plazo objetivo para restituir función. No son frecuencia de backup ni tiempo de copia. Ejemplo incidente 12:00, último punto válido 11:59, servicio operativo validado 12:01: pérdida temporal60 s y duración60 s. Si objetivos60, cumplen frontera; si objetivos59, no. El punto válido depende consistencia y exactitud; una copia última podría ya contener corrupción o estado no autorizado. RTO se mide hasta aceptación funcional, no proceso arrancado. Cronómetro de indisponibilidad puede partir de impacto distinto de conocimiento; declarar definición.

RPO por clase: auditoría documental, base de firmas, storage, cola, datos analíticos reconstruibles, configuraciones e identidad. No todas requieren misma estrategia. Deepquery vector index puede regenerarse si corpus/ACL y versiones están intactos; tiempo de reconstrucción influye RTO. FirmaTraza evidencia y DB deben concordar, RPO de documento y registro firmados alineados. Softland/Odoo pueden requerir reconciliación de transacciones, reportes y multiempresa. Backup de una pieza no garantiza punto conjunto.

Plan: restaurar en entorno limpio aislado, no al original; confirmar integridad, schemas, permisos, prueba funcional, control negativo, health y plan rollback; sólo candidato a reabrir tras owner y monitorización. Mantener comunicación sobre pérdida y tiempos desconocidos, no prometer recuperación hasta medir. Laboratorio calcula RPO/RTO hipotéticos con UTC, sin medir infraestructura.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con rpo.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
