# 20.02 — Taxonomía OWASP API y fronteras de confianza

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L02-politica.md) · [Código](codigo/politica.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Del concepto al flujo de datos

Un endpoint es frontera de confianza incluso en red interna. Puede aceptar un token correcto y usar mal un ID, devolver propiedades excesivas, permitir transición inválida o llamar a servicio con más autoridad. OWASP API Security Top 10 (2023) describe categorías: API1 autorización por objeto, API2 autenticación, API3 propiedades, API4 consumo sin límites, API5 funciones, API6 flujos sensibles, API7 SSRF, API8 configuración, API9 inventario, API10 consumo inseguro de APIs. No es un ranking de tu producto ni datos de incidencia. El módulo 19 trató navegador, parser y egreso; ahora importa quién tiene autoridad.

| Frontera | Entrada | Obligación |
|---|---|---|
| Cliente a edge | Cookie/bearer, método, ruta | TLS, tamaño, ruta, identidad sólo de fuente confiable |
| Edge a API | Contexto, JSON | Emisor, acción, objeto, estado, proyección |
| API a DB | Consulta, tenant | Transacción, rol mínimo, RLS si aplica |
| API a worker | Trabajo, documento | Autoridad acotada, expiración, deduplicación |
| Worker a IA | Contexto, respuesta | Recuperación autorizada, límites, datos no confiables |
| API a auditoría | Evento | Proyección mínima, integridad |

### Evidencia, no solamente título de vulnerabilidad

Supón PATCH /documentos/1. Una política ingenua comprueba editor, mientras la de negocio exige scope, cuenta activa, mismo tenant, dueño/ACL y estado editable. La matriz cubre cada dimensión. Una respuesta denegada no entrega metadatos de B y el documento queda intacto. Un status 404 no demuestra ausencia de efecto.

Redacta amenazas con hipótesis y control: si el worker consume contexto del cliente sin revalidar, podría ejecutar trabajo tras baja; control: job autorizado acotado, decisión vigente antes de ejecución, transacción. Evidencia: documento sintético intacto tras revocación, trabajo cancelado, evento con versión de política. Prioriza recursos administrativos, firma, exportación, búsqueda por embeddings y conectores de terceros. No ejecutar pruebas contra productos reales sin plan autorizado.

**Pregunta:** una API autenticada con MFA filtra documento de B en búsqueda A. Es autorización de recurso, no un fallo de MFA. La remediación debe actuar sobre recuperación y proyección, no añadir otro factor.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L02-politica.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R380, R381 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
