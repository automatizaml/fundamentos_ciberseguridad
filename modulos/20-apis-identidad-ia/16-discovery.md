# 20.16 — Discovery, metadatos, JWKS y rotación

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L16-jwks.md) · [Código](codigo/jwks.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Inicializar confianza

La API necesita saber qué issuer acepta y qué claves verifican. OIDC Discovery publica metadata (issuer, endpoints, jwks_uri y capacidades). Configurar issuer confiable y coincidencia exacta, validar HTTPS y política de egreso. JWKS publica claves públicas JWK (kty, kid, use/key_ops, alg, material según tipo). kid selecciona, no acredita origen. No usar jku/x5u arbitraria del header como destino confiable.

Rotar: preparar clave en KMS, publicar pública antes de emitir, aceptar ambas durante solapamiento, dejar de emitir vieja, retirar cuando expiren tokens más tolerancia/propagación; en compromiso aplicar revocación de emergencia. Cache JWKS tiene TTL, stale máximo y refresh controlado para kid desconocido; no amplificar consultas por entrada sin presupuesto. Red caída no convierte verificador en aceptación. Usar cache válido sólo bajo política documentada. Privada no está en JWKS.

| Fase | Emisor | RS |
|---|---|---|
| Preparar | Nueva clave en gestor | Validar configuración |
| Publicar | JWK pública nueva | Refresh controlado |
| Activar | Firmar nueva | Verificar ambas |
| Retirar | Quitar vieja | Denegar tokens de vieja |
| Incidente | Revocar/detener | Invalidar cache y revisar alcance |

RS no necesita clave privada para verificar firma asimétrica. En HMAC quien verifica con secreto compartido también puede firmar; evaluar implicación entre servicios. No reutilizar clave JWT con webhook, pepper, TLS. En jwks.py dos RSA y kid diferentes validan durante solapamiento; retirar vieja invalida viejo y nuevo continúa. No JWKS remoto, KMS, TTL ni sincronización. Plantilla de rotación exige responsable, fecha, solapamiento, evidence y rollback si no hay compromiso; negar si no se resuelve una clave confiable.

**Pregunta:** un kid desconocido no permite consultar URL elegida por token. Sólo metadata preaprovisionada, egreso permitido, límite y rechazo si no válida.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L16-jwks.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R398, R405, R406 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
