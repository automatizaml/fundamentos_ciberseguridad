# 31 · Auditoría, pruebas de seguridad y autorización

Antes de ejecutar cualquier prueba, precisar sistemas, propietarios, acciones, tiempos, datos y límites. Una aprobación genérica del gerente no necesariamente cubre proveedor cloud, datos de un cliente o infraestructura compartida. En el curso se usan solo fixtures sintéticos.

Reglas de compromiso: responsables, activos autorizados, límites de impacto y técnicas, evidencias permitidas, prohibiciones, coordinación, ventana, comunicación de contingencia, revocación y limpieza. La autorización debe poder comprobarse y actualizarse. Separar entorno de producción del de pruebas; si surge indicio fuera de alcance, detener y escalar.

Ejemplo: en un documento ficticio se detecta que el usuario A solicita una referencia del tenant B. Basta demostrar denegación o exposición usando dos tenants sintéticos propios; no abrir documentos reales para probar gravedad. Una prueba de autorización de objetos requiere resultado positivo del actor legítimo y negativo del ajeno; ambas evidencias importan.

[L26](laboratorios/L26-alcance.md) evalúa alcance fechado y acciones explícitas, deniega desconocidos. No realiza exploración real. Vincular con [módulo 13](../13-evaluacion-autorizada/README.md), [módulo 16](../16-validacion-remediacion/README.md) y [módulo 29](../29-auditoria-controles/README.md). Fuente [R933](referencia/fuentes.md#r933).
