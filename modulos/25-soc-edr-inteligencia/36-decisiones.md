# Lección 36 — Respuesta EDR: aislamiento, cuarentena y límites de seguridad

[Índice](README.md) · [Anterior](35-evaluacion.md) · [Siguiente](37-soar.md)

## Desarrollo técnico

EDR puede ofrecer acciones de respuesta como aislar dispositivo, recopilar paquete de investigación o cuarentena según plataforma, versión, permisos y conectividad. No son equivalentes: aislamiento cambia comunicación y puede afectar DB, backups, usuarios, supervisión e incluso canal del agente; cuarentena modifica disponibilidad del archivo. La acción puede ser irreversible o requerir recuperación. No ejecutar en sistemas reales sin autorización expresa, evaluar causa y continuidad. No desactivar sensor, no eliminar archivos, no ejecutar live-response scripts. Decidir menor impacto: recopilar evidencia mínima y escalar antes de cambios; evaluar herramienta y plan de rollback/precondiciones.

decision.py toma scope, confianza, impacto, criticidad, continuidad y aprobación. Fuera alcance STOP_SCOPE; baja/media confianza COLLECT_MORE; crítico sin continuidad ESCALATE_CONTINUITY; high impact sin aprobación REQUEST_APPROVAL; incluso aprobación PROPOSAL_ONLY. No llama APIs ni administra máquinas. Una decisión real depende de procedimiento incidente y titular, no se automatiza por modelo. Si posible compromiso de cuenta, revocación gestión identidad requiere preservar evidencia y evaluar usuarios/dependencias, no script aquí. Falso positivo de archivo legítimo podría parar firma/nómina; revisar hash/release/ticket y propietario. Definir confirmación de resultado, rollback, owner, expiry y salud de servicio. M27 tratará respuesta paso a paso dentro de ámbito defensivo.

## Práctica y evidencia

- [Laboratorio 27: decision](laboratorios/27-decision.md) · [Código](codigo/decision.py)
- [Laboratorio 30: segmentacion](laboratorios/30-segmentacion.md) · [Código](codigo/segmentacion.py)
- [Laboratorio 28: soar](laboratorios/28-soar.md) · [Código](codigo/soar.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R768, R791, R756, R788 en el [catálogo de fuentes](../../docs/referencias.md).
