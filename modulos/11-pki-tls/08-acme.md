# 08. Automatización de certificados mediante ACME

Emitir un certificado una vez no resuelve el ciclo de vida. El certificado vence, la clave debe rotar según política, el DNS cambia, aparecen instancias nuevas y se deprecian algoritmos. ACME (RFC 8555, R156) estandariza la comunicación entre cliente y CA para emisión automatizada. No exige entregar la clave privada de servicio a la CA. Se distinguen una clave de cuenta ACME, que autentica solicitudes, y claves de certificados de servicio, que prueban posesión en CSR/TLS. La cuenta debe gestionarse como activo sensible distinto.

## Recursos y mensajes del protocolo

El cliente consulta un directorio que publica URL de newNonce, newAccount, newOrder, revokeCert, keyChange y otros recursos soportados. Para evitar repetición, las solicitudes firmadas JWS incluyen un Replay-Nonce, además de URL y algoritmo. Según solicitud y registro, la cabecera protegida contiene jwk (clave pública de cuenta) o kid (identificador de cuenta). No confundir JWS con el certificado final. El servidor comprueba firma de cuenta, nonce y autorización. POST-as-GET, con payload vacío firmado, recupera recursos según el protocolo.

newOrder declara identificadores, por ejemplo portal.test y api.test. Cada autorización proporciona desafíos para demostrar control. El servidor devuelve una orden con URL de autorizaciones y finalize. El cliente configura el desafío, avisa y consulta estado hasta verificarlo o fallar. Con autorizaciones válidas la orden queda ready; finalize envía CSR DER base64url sin padding; la CA verifica que el conjunto de identificadores concuerde y aplica política de emisión. Processing indica trabajo de emisión; valid ofrece la URL del certificado; invalid implica investigar el motivo y crear/reintentar conforme a política. Estados y transiciones son del servidor: el cliente no decide unilateralmente «valid».

```mermaid
stateDiagram-v2
 [*] --> pending
 pending --> ready: autorizaciones válidas
 pending --> invalid: autorización falla
 ready --> processing: finalize CSR
 processing --> valid: emisión
 processing --> invalid: política o fallo
 valid --> [*]
 invalid --> [*]
```

## Tipos de desafío

HTTP-01: publicar un recurso bajo /.well-known/acme-challenge/ asociado a token. El valor key authorization concatena token, punto y thumbprint base64url de la JWK de cuenta (RFC 7638). El validador de la CA obtiene el recurso conforme a su política. La ruta debe llegar al cliente ACME correcto pese a proxies, balanceadores y redirecciones; no autoriza wildcard.

DNS-01: se calcula base64url sin padding de SHA-256(key authorization) y se publica en TXT bajo _acme-challenge.<identificador>. Permite wildcard con los requisitos de CA. La propagación y delegación DNS importan: varios servidores autoritativos pueden devolver valores diferentes durante un cambio. La credencial de API DNS no necesita necesariamente controlar toda la zona; usa permisos acotados y coloca automatización en un entorno protegido. Un token DNS con permiso de edición global puede ampliar el impacto de compromiso por mucho más que el certificado.

TLS-ALPN-01 (RFC 8737) valida control de un endpoint usando un protocolo ALPN especial y certificado de desafío con extensión crítica específica. Exige que el terminador TLS soporte el flujo correspondiente, no simplemente que abra el puerto. No es el protocolo HTTPS de aplicación. La disponibilidad de cada método depende de la CA.

El laboratorio M usa portal.test y api.test, nombres reservados de prueba, modelo local y valores sintéticos. No hay comunicación con CA ni NS, ni emisión en internet. Simula transición, rechazo de CSR con conjunto distinto, rechazo de identificador no permitido y calcula valores locales; no implementa JWS, nonce de servidor, desafío real ni API ACME.

## Renovación como proceso de confiabilidad

Un ciclo confiable no equivale a ejecutar un comando cuando quedan dos días. El proceso inventaría emisor, cuenta, serial, hosts, expiración, destino y responsable; determina ventana segura de renovación bajo política de CA; obtiene certificado y cadena; verifica nombre, propósito, fechas y coincidencia de clave con certificado; prepara despliegue atómico; comprueba endpoint local y conserva evidencia; recarga sin interrupción conforme a servicio; confirma nueva huella y nueva fecha observadas por consumidores. Debe detectar fallos suficientemente temprano para un reintento o intervención.

ACME Renewal Information (ARI, RFC 9773) permite a CA sugerir ventanas de reemplazo a clientes compatibles; verificar soporte. No codifiques una vida útil pública fija como si nunca cambiara: políticas CA/B Forum y CA evolucionan, consulta fuentes R163. La estrategia de rotación y expiración debe tolerar cambios de configuración. Certificate Transparency es un mecanismo de transparencia de emisión pública, no una comprobación completa de autorización; vigilar emisión inesperada es una señal adicional. CAA (RFC 8659) permite publicar política de CA autorizadas; las CA aplican política de emisión según normativa, no es un firewall de TLS del cliente.

## Diseño para SaaS

En un VPS con Nginx y varios subdominios propios, separar control DNS de contenedores de aplicación reduce blast radius. Usar claves y certificados por grupo de servicios con igual política de riesgo, sin copiarlas indiscriminadamente entre máquinas. Evitar que el proceso web tenga permiso de emitir certificados fuera de su ámbito. Si un próximo despliegue no puede leer nueva clave por permisos, se mantiene la versión operativa hasta realizar diagnóstico; no se hace fallback silencioso a validación deshabilitada. Una réplica atrasada puede seguir sirviendo certificado antiguo: comprobar instancias tras el cambio. Seguridad del renovador, monitoreo y rollback forman parte del control.

[Laboratorio M](laboratorios/M-acme.md) y [N](laboratorios/N-inventario.md). La prueba de ACME real y renovación de producción queda fuera del entorno del curso; deberás elegir CA, revisar su documentación y habilitar staging en un entorno exclusivamente autorizado.

Siguiente: [registros TLS](09-tls-registros.md).
