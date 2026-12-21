# 20.23 — Identidad de servicios y client credentials

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L22-api_keys.md) · [Código](codigo/api_keys.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Máquina no persona

Client credentials concede acceso al cliente confidencial en su propio nombre o conforme a autorización previamente acordada. No hay usuario final activo en ese grant. El AS autentica aplicación mediante mecanismo soportado: secreto gestionado, private_key_jwt, mTLS u otro perfil. El RS distingue identidad de servicio (client_id/sub según contrato) de usuario; no simular usuario ni fabricar identidad "admin". Define service account por workload y entorno, no un secreto universal para todas las integraciones.

Si un worker analiza PDFs, necesita leer sólo cuarentena permitida y escribir resultado de análisis, no firmar documentos. Si otro responde consultas RAG, necesita corpus acotado y la identidad original como contexto de delegación, no permiso de exportación universal. Sepárense entorno desarrollo, staging y producción, cuenta de servicio, propósito, audiencia, scopes y tenant. Acciones cross-tenant de backoffice requieren política y doble control específico, no rol oculto de API client.

### Credenciales de cliente

Secreto en backend/gestor, rotación, lectura por runtime autorizado, sin logs ni commit. Un secreto estático compartido tiene problemas de distribución: dos réplicas poseen el mismo valor; una exposición afecta todas. Autenticación asimétrica permite credenciales por componente y rotación de clave pública según perfil. Habilitar tokens de corta vida y audiencia exacta. Un job de larga duración debe reobtener autoridad controlada o revalidar estado; no heredar token humano más allá del contexto. En redes Docker, service discovery no otorga privilegios. mTLS/TLS e IAM complementan.

Api_keys.py no implementa client credentials OAuth: muestra clave aleatoria de servicio, digest, tenant, permiso, expiración y revocación. La API key propia puede ser útil en integración de pocos clientes con contrato claro; no es un bearer de OAuth por declarar header. Usa alta aleatoriedad, identificadores no secretos, hashing/reposo y rotación con overlap controlado, rate limits, scopes, auditoría, no compartir con usuario. Si necesitas federación, consentimientos, scopes estándar y revocación, elegir OAuth/IdP mantenido.

**Pregunta:** si servicio de A recibe una credencial válida para B, debe denegar antes de la consulta. Un cliente confidencial no se vuelve administrador por poseer secreto.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L22-api_keys.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R399, R400, R416 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
