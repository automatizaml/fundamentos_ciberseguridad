# 20.30 — Webhooks, consumidores externos, HMAC y replay

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L24-webhook.md) · [Código](codigo/webhook.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Entradas server-to-server

Webhook es notificación asíncrona emitida por otro servicio. No necesariamente llega de una sesión humana. Si endpoint procesa un evento de firma o pago, necesita comprobar emisor, vínculo a integración/tenant, autenticidad, formato, tiempo, replay y transición de estado. TLS autentica servidor receptor ante emisor; para autenticar mensaje se emplean esquema oficial de firma HMAC/asimétrica, mTLS u otro perfil. Seguir documentación del proveedor y canonicalización exacta de bytes; no inventar algoritmo que no coincide.

Modelo: HMAC(K, event_id || delimitador || timestamp || delimitador || body_raw) con alfabeto cerrado y delimitación definida. Verificar antes de interpretar JSON, dentro de límites de bytes, comparar MAC apropiadamente, validar timestamp y event_id vinculado. Una firma sobre body parseado y reserializado puede cambiar bytes o normalización. Un timestamp limita ventana, no evita duplicados en ella. Receptor guarda event ID único por fuente/integración y aplica efectos idempotentes en transacción. No loguear secreto, firma completa, cuerpo sensible; reconoce eventos válidos de estado pendiente. No confiar en body para elegir tenant si ya está vinculado a integración.

Webhook.py usa key efímera HMAC SHA-256, ids cerrados y reloj lógico ±60 segundos. Body alterado falla, válido único, repetido falla y vencido falla. No incluye red, proveedor real, HTTP, cola ni atomicidad distribuida. Para producción, persistir ledger antes/atómico al efecto, manejar recepción/redelivery y out-of-order: la versión/estado del documento no retrocede por evento antiguo. Responder según contrato de proveedor; reintento no debería repetir efecto. Verifica que evento auténtico cumple permiso/negocio antes de cambiar documento: MAC prueba integridad y autenticidad bajo clave, no legitimidad universal.

### Diagnóstico

Si un webhook legítimo falla, revisa bytes crudos, tiempo, emisor, clave activa y formato usando fixtures; nunca desactivar verificación. Rotación mantiene claves acotadas por integración durante overlap y retira previas; compromiso requiere revocación. Probar expiración, reuso, evento de otro tenant, JSON ambiguo y orden de entrega. No generar envíos a terceros.

**Pregunta:** HMAC de webhook no demuestra que usuario firmó documento; acredita mensaje de proveedor bajo clave y se valida contra evidencia/estado propio.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L24-webhook.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R383, R421, R401 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
