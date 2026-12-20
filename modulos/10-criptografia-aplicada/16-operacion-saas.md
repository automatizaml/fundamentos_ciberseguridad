# 10.16 — Implementación profesional en SaaS: contrato, inventario, pruebas y disponibilidad

[Índice](README.md) · [Anterior](15-envelope.md) · [Evaluación](evaluacion.md)

**Objetivos:** convertir mecanismos en controles de diseño verificables, elaborar contrato de almacenamiento/documentos, métricas e inventario y plan de respuesta a exposición de claves. Integrar FastAPI, PostgreSQL/RLS, Nginx, contenedores y backups de manera conceptual, sin despliegue ni cambios.

## 1. Definir flujo de lectura y escritura antes que código

Portal ficticio de documentos laborales y firma: usuarios pertenecen a tenant y tienen permisos de lectura/escritura. El API resuelve autorización con sesión autenticada y objeto. Al registrar documento, valida tipo/longitud, genera ID único de objeto y versión, crea DEK fresca, llama AEAD con AAD derivado de tenant, identificador, revisión y perfil. La wrapper se hace bajo KEK permitido. Guarda íntegramente sobre y versión, almacena las evidencias de digest/firmas según objetivo. Si almacena objetos en bucket separado de metadata Postgres, staging con objeto inmutable, confirmación y limpieza de huérfanos; no asumir transacción distribuida automática. Si falla generación/unwrap o autenticación, no guardar plaintext en lugar del sobre ni permitir lectura degradada. Frontend no recibe claves.

En lectura: autoriza por objeto y tenant (RLS adicional, rol de servicio sin bypass donde corresponda); obtiene metadata de fuente controlada; valida campos, versión/algoritmo, clave permitida y límites; obtiene DEK; descifra autenticado con AAD desde la ruta/identidad autorizada y revisión; procesa dato solo si correcto. La fila de base puede contener tenant_id del registro, pero se verifica contra identidad y consulta; un operador con capacidad de cambiar datos no debería poder trasladar ciphertext íntegro entre filas y validarlo bajo tenant/doc incorrectos. Para controlar rollback, compara versión con estado monotónico/de confianza; un tag válido no prueba frescura.

Representación PostgreSQL conceptual, no DDL desplegable: objeto (tenant_id,doc_id,revision,...), restricciones unique por tenant y revisiones, key_id, format_version, nonce BYTEA, wrapped_dek BYTEA, ciphertext BYTEA (o locator de objeto), tag incluido según API. No guardar PIN/password ni DEK en columna. Los índices de contenido, búsquedas de texto/full-text/embeddings y copias intermedias pueden revelar material: evaluar cuándo se descifra y dónde se almacena cada derivado. Un RAG que indexa documento tras descifrar genera vector y quizá chunks en otro almacén; la exposición de Qdrant/worker es independiente de tener PDF cifrado. Retener únicamente lo necesario, aplicar ACL/RLS o filtro autorizado antes del retrieval y controles de infraestructura. La firma electrónica simple, validez de consentimiento y cadena de custodia requieren estudio separado; hash no es prueba legal suficiente por sí solo.

## 2. Controles operacionales de secretos

No incluir clave en repositorio, imagen Docker, build args, comando con argumentos, logs, tracebacks ni respuestas JSON. Un archivo .env excluido de Git no es gestor de claves: puede filtrarse por backup, endpoint de estáticos, permisos o CI; si una clave real fue expuesta no retirar solo archivo, revocar/rotar, evaluar alcance e historial. Usar identidad de workload y permisos de KMS por operación/tenant cuando posible, secretos de vida acotada y aprovisionamiento controlado. Evitar que el contenedor pueda leer secretos de otros servicios. Secret injection mediante canal seguro y permisos del SO no garantiza que proceso comprometido no acceda a la memoria; HSM/KMS limita exportación/operaciones según política.

Cifrado de tránsito: Nginx termina TLS en perímetro, luego backend puede requerir TLS/mTLS según amenaza; no asumir que tráfico interno es seguro o que TLS protege de logs en proxy. Base de datos cifrada puede proteger archivos, pero no SQL legítimo de credencial robada. El módulo 11 verificará certificados/chains/TLS. En Mac/Windows/Linux, soporte de backend depende de librerías, versión y hardware. Registrar python, versión cryptography y versión OpenSSL vinculada al backend, no solo binario openssl de shell. Las tres pueden diferir. Evitar confundir disponibilidad del algoritmo con cumplimiento FIPS.

## 3. Inventario de claves y criptografía

| Campo | Ejemplo sintético | Finalidad |
|---|---|---|
| asset / purpose | DOC-STORE/DEK | identificar aplicación y rol |
| algorithm/profile | AES256GCM-v1 | permitir migración |
| key_id / version | tenant-A:v2 | referencia no secreta |
| key authority | KMS documental | delimitar administración |
| scope | tenant A; documentos | radio |
| status | activa / solo descifrado / retirada | transición explícita |
| created / expires | fechas ficticias | criptoperiodo e inventario |
| usage limits | por clave/documento | contar invocaciones y longitud |
| dependencies | backups y réplicas | restauración |
| recovery owner | rol seguridad / continuidad | separación |
| evidence | tests y métricas | control verificable |

No incluir valor de claves. Política de criptoperiodo depende de riesgo, algoritmo, frecuencia, volumen bajo clave, exposición y estándar. Cuentas de usuarios, secretos de firma, tokens API, claves de aplicación y KEK no son equivalentes. Diferenciar rotación programada de respuesta a compromiso; desactivar escritura con anterior, retener unwrap/verify si política permite, revocar acceso y medir dependencia. Los respaldos de KEK tienen impacto opuesto: asegurar disponibilidad sin ampliar exposición; custodia segregada, dual control cuando corresponda, pruebas de restauración con datos sintéticos. Destrucción criptográfica requiere que no existan copias de clave recuperables y que registros no tengan plaintext secundario; no es simplemente borrar fila.

## 4. Matriz de pruebas de aceptación

| Prueba | Esperado | Evidencia |
|---|---|---|
| Correcto (clave, AAD, nonce, tag) | Apertura | booleano sin plaintext sensible |
| Tag modificado | Rechazo sin salida | InvalidTag interno |
| AAD tenant/doc distinto | Rechazo | prueba cruzada |
| Versión/algoritmo fuera de perfil | Rechazo previo a cripto | caso negativo |
| Payload superior a límite | Rechazo antes de asignación/derivación | tamaño y estado |
| Webhook repetido | Efecto no repetido | estado/idempotencia |
| Rotación v1→v2 | Nuevos v2, antiguos legibles si permitidos | inventario |
| Rewrap | Cuerpo/nonce sin cambios, metadata nueva | propiedad y verificación |
| KMS no disponible | Fallo cerrado y reintento acotado | alerta y métricas |
| Restauración autorizada | Sobre íntegro, versión y clave disponibles | acta de recuperación |
| Usuario sin autorización | No llega a unwrap | test de autorización |
| Snapshot previo a reinicio | Nueva DEK/epoch seguro para nuevas escrituras | runbook |

Los tests locales cubren parte criptográfica con valores sintéticos; no prueban RLS, almacenamiento, KMS real, idempotencia distribuida o restauración. No prometer cumplimiento ni seguridad auditada. Test unitario contrasta casos; pruebas integración en ambiente autorizado verifican composición; auditoría revisa configuración, amenazas, librerías y gestión. Vectores públicos validan interoperabilidad de una implementación en casos específicos, no constituyen certificación. 
## 5. Caso de incidente: copia de configuración expuesta

Medidas: restringir acceso y detener nuevas escrituras con clave sospechosa según runbook; preservar evidencias y determinar qué tipo de secreto (token, KEK, DEK, firma, pepper), alcance de identidades, duración y objetos dependientes; revocar/rotar credenciales, activar nuevas KEK bajo política, analizar exposición de ciphertext antiguo, rewrap cuando suficiente o recifrado si DEK/KEK comprometida. Revisar permisos, CI, backups y telemetría; notificaciones conforme políticas/obligaciones aplicables (no se ofrece consejo legal). Si pepper de contraseñas comprometido, tratamiento difiere de DEK; evaluar reinicio de credenciales y perfil Argon2 con equipo de seguridad. No ocultar problema borrando historial si token sigue activo. No acceder a infraestructura ajena ni publicar claves como parte de informe. 

**Ejercicio integrador:** prepara arquitectura de dos tenants, un evento HMAC, almacenamiento de datos en sobre y verificador Argon2id. Proporciona decisiones y su razonamiento, pruebas de rechazo, presupuesto de recursos y plan de rotación. No implementar API externa ni instalar servicios en este módulo. Consulta [laboratorio 10-P](laboratorios/10P-presupuesto.md), [evaluación](evaluacion.md) y [recetas](anexos/F-recetas.md).

**Fuentes:** R124, R137, R140, R143, R145. Referencias de diseño, no configuración exacta de un producto.
