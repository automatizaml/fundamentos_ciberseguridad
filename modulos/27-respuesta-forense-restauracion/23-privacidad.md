# 23. Minimización, custodia, retención y compartición

[Índice](README.md) · [Código relacionado](codigo/privacidad.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

La investigación aumenta tentación de guardar todo. Datos de cliente, trabajadores y secretos pueden estar presentes en logs, capturas, archivos y backups. La evidencia debe limitarse a pregunta, titular, alcance, fuente, ventana y autoridad; minimizar y clasificar antes de compartir. No conservar OTP, magic links, RUT, nómina, prompts, tokens o documentos reales en repo. Evidencia original cuando es necesaria se mantiene en almacén controlado; reporte redactado usa referencia opaca y explicación. Hash de dato predecible no es anonimización. Compartir con proveedor/autoridad requiere procedimiento y canal oficial; no publicar indicadores derivados de datos privados.

El programa minimize aplica allowlist escalar limitada a 128 chars, no garantiza contenido permitido libre de secreto: campo request_id podría contener token mal etiquetado. Probar productor y validación semántica, restringir acceso también en at-rest/backups. Retención de evidencia difiere de retención de logs: hold puede impedir eliminación; requiere responsable, justificación y fecha revisión. No destruir evidencia para cumplir regla automática sin revisión. Custodio protege integridad, registro de transferencia y destino. Al dar acceso a copia, controlar lectura/export y evitar copias fuera de ámbito.

En Chile, evaluar deberes de privacidad y ciberseguridad específicos con asesoría. No determinar cumplimiento ni calificar empresas del usuario. Señalar que un informe técnico no concluye validez jurídica de firma ni responsabilidad. Documentar alcance exacto y datos no recogidos, no presentar ausencia como prueba. M31 profundiza normativa.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con privacidad.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R841 — [SWGDE digital evidence collection](https://www.swgde.org/documents/published-complete-listing/18-f-002-2-0/). Alcance, documentación y adquisición.
- R843 — [SWGDE cloud acquisition](https://www.swgde.org/documents/published-complete-listing/23-f-004-best-practices-for-digital-evidence-acquisition-preservation-and-analysis-from-cloud-service-providers/). Procedencia y límites cloud.
- R862 — [Chile Ley 21.663 art. 9](https://www.bcn.cl/leychile/Navegar?idNorma=1202434&idParte=10496172). Deberes sujetos a aplicabilidad.
