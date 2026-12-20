# 15. Operar certificados y diagnosticar HTTPS sin desactivar seguridad

En infraestructura Linux, la diferencia entre «renovación exitosa» y «servicio entregando el certificado nuevo» explica incidentes recurrentes. Hay varias perspectivas: archivo en disco, contexto cargado en memoria, certificado servido por cada réplica, validación del cliente y estado de la aplicación. Un archivo válido puede no estar en uso; una conexión abierta puede no ver la nueva credencial hasta otro handshake. El objetivo es medir la realidad observada sin exponer claves.

## Inventario y controles

Un registro útil contiene ID de servicio, ambiente, endpoint esperado, SAN, issuer, huella SHA-256 del certificado DER, serial (junto al emisor), notBefore/notAfter en UTC, algoritmo/tamaño de clave pública, si aplica EKU, ubicación lógica de credencial (no valor de clave), responsable, fecha de renovación, último resultado y evidencia desde consumidor. Diferenciar huella de certificado y SPKI: la primera cambia por nueva emisión aunque reutilices clave; SPKI identifica clave pública codificada. Para verificar coincidencia cert/clave se deriva la pública de la privada y se compara SPKI DER en ambos. No imprimir PEM privado ni subirlo al repositorio. La elección de política y vigencia depende de tipo de certificado y CA.

Alertas con umbrales definidos, por ejemplo 30/14/7/1 días según ciclo configurado y vida útil, evitarlas si se contradicen con vida corta intencional; mide cobertura. Una alerta debe identificar propietario y acción, no solo fecha. Verificar que cada instancia sirve nueva huella y cadena con conexión fresca. Si un balanceador puede entregar múltiples credenciales, comprobar inventario de instancias y ruta real desde consumidores autorizados. En sistemas con certificación al vencer, probar regeneración y rollback antes de producción; no restaurar claves comprometidas.

## Método de diagnóstico por etapas

| Nivel | Evidencia solicitada | Interpretación |
|---|---|---|
| Resolución | Nombre lógico y dirección prevista | DNS/ruta de resolución |
| Transporte | Conecta TCP a destino autorizado | No prueba TLS |
| Negotiation | versión/suite y error | Configuración de protocolos/grupos/firmas |
| Certificado | ruta, propósito, fecha, SAN | Confianza e identidad |
| Revocación | política y fuente fresca, cuando aplica | Estado separado |
| Aplicación | ALPN y respuesta HTTP | Protocolo, ruta/autorización |
| Operación | huella servida y fecha | Despliegue/recarga real |

En OpenSSL, x509 -noout -subject -issuer -dates permite inspeccionar datos sin verificar confianza. verify con -CAfile (ancla) -untrusted (I) -purpose sslserver -verify_hostname portal.test valida ruta y nombre en OpenSSL según opciones. -verify_ip usa identidad IP. s_client debe incorporar -verify_return_error y -verify_hostname además de -CAfile para mostrar rechazo como fallo, no solo información; -servername selecciona SNI, no equivale a verificar nombre. curl --cacert especifica confianza local y --resolve fija destino local sin cambiar nombre lógico. Evitar -k/--insecure o contextos no verificados incluso «temporalmente»: convierten fallos de validación en conectividad aparentemente exitosa. Todos los comandos ejecutables del anexo usan archivos efímeros propios o metadata de versión. No copiar claves productivas.

## Nginx: ejemplo conceptual (no ejecutado, adaptar paths y servicio)

El edge requiere certificado hoja más intermedias en orden, clave correspondiente y política TLS. Debe poder leer la clave solo con principal autorizado de arranque; no compartirla con todos los contenedores. En enlace HTTPS al backend se precisa su propia validación. Nginx ofrece controles explícitos; consulta R167 para versión y defaults. Fragmento de arquitectura, no configuración lista para instalar:

```nginx
# ilustrativo: archivos y nombres ficticios de un entorno de pruebas
ssl_certificate     /ruta-aula/edge-fullchain.pem;
ssl_certificate_key /ruta-aula/edge-key.pem;
ssl_protocols TLSv1.2 TLSv1.3;

# Dentro de location que conecta a upstream HTTPS autorizado:
# proxy_pass https://upstream_aula;
proxy_ssl_server_name on;
proxy_ssl_name api-interna.test;
proxy_ssl_verify on;
proxy_ssl_trusted_certificate /ruta-aula/ca-interna.pem;
proxy_ssl_verify_depth 2;
```

El valor verify_depth depende de jerarquía y política. proxy_ssl_verify no debe asumirse activado; proxy_ssl_name separa nombre esperado y destino de upstream, y proxy_ssl_server_name habilita SNI para upstream. La sintaxis y efecto deben validarse antes de recarga en versión concreta. No hay prueba en Nginx ni instalación de servicio en este módulo. En Compose evita exponer puerto interno a toda interfaz sin necesidad, monta clave como solo lectura con permisos apropiados, y controla quién tiene acceso al socket Docker. Una clave en variable de entorno puede aparecer en diagnósticos; no uses secretos reales en ejemplos.

## Ejercicios

[N](laboratorios/N-inventario.md) comprueba vencimiento y par clave/certificado sin publicar material sensible. [O](laboratorios/O-https.md) levanta servidor efímero loopback y prueba Python, curl y OpenSSL, uno por invocación. [P](laboratorios/P-openssl.md) contrasta inspección, verificación positiva y negativas, CSR, CRL y ASN.1. No hay servicio permanente, cambios de confianza, DNS ni firewall. Construye una hoja de diagnóstico para «browser OK, API backend no conecta» y documenta hipótesis, prueba que la falsaría, resultado y acción. No confundir ausencia de error en una capa con seguridad de la siguiente.

Siguiente: [arquitectura aplicada](16-arquitectura-saas.md).
