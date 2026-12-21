# 20.41 — Auditoría de identidad, trazabilidad y detección defensiva

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L32-auditoria.md) · [Código](codigo/auditoria.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Evento de decisión y efecto

La trazabilidad debe responder qué actor autenticado actuó por qué sujeto/tenant, qué acción, sobre qué clase de recurso/referencia, cuándo, con qué versión de política, cuál decisión y cuál efecto. No registrar credenciales, tokens, payload de documentos, respuestas de modelo, consultas sensibles, URL de capacidad, passwords o TOTP. Correlación no es autorización ni garantiza autenticidad; ID aleatorio controlado por servidor ayuda unir eventos. Logs que incluyen inputs arbitrarios pueden introducir inyección de log o datos personales; esquema tipado, sanitización/proyección, reglas de retención y acceso.

Distingue intento recibido, auth válida/ inválida, autorización allow/deny, validación body, transacción commit/rollback, job enqueue/run, resultado, revocación y retest. En API aula se registran decisiones de permiso, no efecto de todos los requests; después de error 422/413 puede haber decisión de objeto permitida pero sin mutación. No contar evento PERMITIDO de política como edición exitosa. En producción instrumentar commit y outbox transaccionales, correlación end to end, contextos de actor/sujeto/trazas sin credenciales. Protege logs con segregación de permisos, almacenamiento append-oriented, integrity/hash y alerta de borrado; un hash de log solo no demuestra origen.

### Señales y métricas

| Señal | Hipótesis | Acción |
|---|---|---|
| Auth fallos elevados | Credencial incorrecta o abuso | Correlacionar cuota, servicio y actor |
| Refresh reuso | Carrera o exposición | Revocar familia conforme política, investigar |
| Cross-tenant denegado | Error cliente o riesgo | Examinar patrón y retest |
| Scope insuficiente | Cliente mal configurado | No ampliar scope automáticamente |
| Caída de JWKS | Red/cache/config | Verificar issuer/metadata, fail policy |
| RAG ACL rechazadas | Corpus/identidad incorrectos | Confirmar filtro y versión |
| Tool no permitida | Propuesta fuera de contrato | Rechazar y revisar catálogo |

Métricas: proporción fallos auth entre peticiones auth, revocación p95 y máxima, tiempo de rotación, operaciones denegadas por política, cuenta deshabilitada con sesión pendiente, consultas RAG sin candidatos permitidos (no revelar corpus global), tool requests/consumo, porcentaje controles probados. Los denominadores importan; aumento de fallos con más tráfico no necesariamente abuso. Logs de seguridad contienen datos personales potenciales; mínimo, acceso restringido, retención conforme política. No retener raw por comodidad.

Auditoria.py proyecta sólo acción, resultado, actor, tenant, correlación, política desde vocabulario cerrado de aula. No timestamps, SIEM ni almacenamiento. En staging añadir UTC y fuente sincronizada, niveles, integridad, retención, alertas y simulación de incidente. Consultar módulos 24–27 posteriormente.

**Pregunta:** ¿por qué registrar token para diagnosticar es mala idea? Se convierte en credencial reusable para lectores de logs; usa identificador no secreto y causa tipada.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L32-auditoria.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R431, R417, R385 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
