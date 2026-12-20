# Plantilla 05 — Hallazgo individual

**H1 (ejemplo sintético)** — Política de caché ausente en perfil B1.

- Control/requisito/versión: C-CACHE-01; perfil aula.
- Objeto, versión y casos: HTTP fixture B1; T2/T3 de laboratorio K.
- Condición observada: 200 y 403 correctos, sin no-store en /estado.
- Evidencias: IDs de prueba, formato, digest y referencia privada de aula.
- Impacto comprobado: desviación contractual del fixture; **no** exposición de datos confirmada.
- Impacto plausible / supuestos: precisar si hay caché y tipo de datos; no extrapolar al SaaS real.
- Causa técnica: rama del fixture no aplica la política; causa de proceso pendiente.
- Severidad/fuente/confianza: no asignar CVE/CVSS/EPSS ficticios como reales.
- Prioridad contextual revisada: ___, razones ___.
- Recomendación: aplicar política y conservar funcionalidad; validar también control base.
- Responsable y fecha objetivo: ___.
- Estado/historial/aceptación de riesgo si aplica: ___.
- Retest: mismo contrato y nueva build, T1/T2/T3, evidencia de antes/después.

Si se detecta información inesperada, detener y escalar según RoE; no adjuntarla al repositorio público.
