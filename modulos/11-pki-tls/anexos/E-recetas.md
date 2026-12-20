# Anexo E — Recetas de diagnóstico y verificación

Procedimientos para correlacionar evidencia en el laboratorio. Todos los comandos se ejecutan desde el módulo. No cambies confianza ni uses endpoints ajenos. Cada receta contiene una hipótesis y criterio observable; no son recetas de despliegue.

| Síntoma o pregunta | Procedimiento | Interpretación y acción |
|---|---|---|
| 1. «Firma válida» pero no hay confianza | Ejecuta `python3 -B codigo/openssl_lab.py verify` y `python3 -B codigo/openssl_lab.py missing-intermediate` | Un rechazo con intermedia ausente muestra dependencia de ruta; entregar cadena correcta. |
| 2. Certificado no corresponde al hostname | `python3 -B codigo/openssl_lab.py wrong-name`; compara SAN mediante caso x509-san | Comprobar referencia derivada de URI y nombre del certificado, no ignorar nombre. |
| 3. Acceso por IP falla aunque DNS funciona | Casos verify-ip y wrong-ip; compara DNS-ID y IP-ID en laboratorio E | Una dirección IP precisa SAN IP; no usar CN como atajo. |
| 4. ¿Es hora incorrecta o vencimiento? | Caso x509-dates y pruebas Chain.test_expired/Chain.test_future | Contrastar UTC, ventana y hora de referencia; sincronizar reloj de modo autorizado. |
| 5. Proximidad de renovación | x509-checkend y x509-checkend-late; ejecutar inventario.py | Un umbral es riesgo operativo, no revocación. |
| 6. ¿Coincide certificado con privada? | Laboratorio N, comparar SPKI pública | No imprimir/exportar clave privada: coincidencia exacta y actualizar archivos de forma atómica. |
| 7. CSR válida, emisión rechazada | Laboratorio C, casos ca_request y DNS distinto | PoP no autoriza SAN ni CA. |
| 8. Revocación CRL | Casos crl-revoked y crl-clear | Una misma cadena puede ser válida sin comprobación de estado y rechazarse con CRL aplicable. |
| 9. OCSP dudoso | Ejecuta revocacion.py y filtro Revocation | Separar unknown, obsoleto y CertID distinto; documentar política. |
| 10. Cliente viejo incompatible | Comparar ambas versiones con tls_bio.py, filtro TLS.test_version | No habilitar legado; revisar capacidades, política y actualización. |
| 11. ¿Por qué la cabecera dice 0303? | clienthello.py y tls_records.py | supported_versions anuncia 0304; versión efectiva aparece en tls_bio.py. |
| 12. TLS activo pero HTTP no responde | Ejecuta https_local.py python y curl | Distinguir conexión/handshake de petición HTTP y estado. OpenSSL en aula solo comprueba handshake. |
| 13. ALPN erróneo | Ejecuta sni_alpn.py y laboratorio L con ofertas distintas | Revisar protocolo realmente seleccionado, no asumir h2. |
| 14. mTLS falla antes de aplicación | Filtro Mutual.test_no_client y Mutual.test_server_eku_for_client | Certificado cliente/propósito exigido. Emitir credencial correcta y no relajar verify_mode. |
| 15. mTLS conecta pero acceso denegado | Laboratorio K con tenant B y delete | Es una denegación correcta de autorización; no alterar CA. |
| 16. Renovación ACME no avanza | acme_model.py, pruebas ACME.test_before_ready/test_wrong_csr | Identificar estado y autorización pendiente; modelo no comprueba DNS real. |
| 17. Después de recarga persiste certificado anterior | Comparar huella en inventario y diseño de la lección 15; en práctica observar nueva PKI efímera | Planificar conexión fresca y revisión por réplica en staging autorizado; no se recargó Nginx real. |
| 18. Duda sobre secreto de handshake | tls_schedule.py y Schedule; inspecciona solo vector público | Muestra separación de secretos por fase/dirección. Nunca habilitar keylog en producción. |

Para cada caso entrega evidencia antes/después, hora, descripción del control, resultado esperado y observado, límites de prueba y acción propuesta. Si no puedes verificar un caso en tu plataforma, deja constancia de ello; no declares corrección de producción basándote en la simulación.
