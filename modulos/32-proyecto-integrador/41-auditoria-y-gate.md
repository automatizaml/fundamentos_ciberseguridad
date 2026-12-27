# 41 · Evaluación autorizada y gate de despliegue

Un gate es una decisión de proceso, no certificado. app/ops.py recibe conjunto de criterios requeridos, observaciones con estado, huella de evidencia, dueño, alcance y ventana de validez. Si falta criterio, no tiene evidencia, scope no coincide, fecha vencida o resultado NOT_RUN/UNKNOWN, devuelve HOLD. Si todo está presente, HUMAN_REVIEW_REQUIRED, nunca autoaprobación. Un digest sintético fixture no prueba evidencia real.

El expediente real enlaza criterios a evidencia privada, versión/commit, ambiente, herramienta, salida, responsable, limitación y revisión. Revalidar si cambia el artefacto, contexto, fecha, regulación y amenaza. No usar prueba de configuración estática como verificación runtime. Incluir retest independiente después de remediación y registrar riesgo residual; no ocultar fallas. [Módulo 29](../29-auditoria-controles/README.md).

Aquí se verificaron tests locales y TLS, pero no Docker engine, PostgreSQL, Nginx, Prometheus, KMS, IdP o plataforma cloud. Checklist de staging explícito; no se realiza evaluación productiva ni explotación. El estudiante debe defender pendientes y propuesta de cierre, no maximizar verde.

Reglas de compromiso: propiedad/autorización, alcance exacto, datos sintéticos, ventanas, límites de impacto, detención y evidencia. Si aparece acceso o activo fuera de alcance, detener y escalar. El curso no utiliza infraestructura de terceros.
