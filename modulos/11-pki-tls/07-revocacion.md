# 07. Revocación: CRL, OCSP, vigencia y decisiones ante fallos

Revocar es informar que un certificado ya no debe aceptarse antes de su expiración. Ejemplos: compromiso de clave, emisión improcedente, cambio de afiliación o reemplazo por razones de política. Revocar una hoja no cambia sus bytes ni la firma de la CA; la información llega como evidencia posterior. No existe propagación instantánea universal a todos los clientes; un consumidor tiene que usar una fuente y política compatible. Expiración, revocación, confianza y autorización son propiedades diferentes.

## CRL (Certificate Revocation List)

Una CRL X.509 contiene un cuerpo TBSCertList, algoritmo y firma. El cuerpo incluye issuer, thisUpdate, normalmente nextUpdate, una lista opcional de entradas (número de serie, fecha de revocación, extensiones de entrada) y extensiones. El serial identifica al certificado dentro del ámbito del emisor, no globalmente. Comprobar solo el serial en una lista descargada pone al consumidor en manos de quien suministra la lista: hay que verificar emisor, firma de la CRL mediante una clave autorizada para cRLSign, vigencia y ámbito aplicable.

Un punto de distribución (CRL Distribution Points) señala dónde buscar información. Puede haber CRL indirectas, segmentadas por razones, delta CRL y diferentes ámbitos. Por ello «no listado» significa solo que una lista adecuada, auténtica y vigente para ese ámbito no contiene el serial. No significa que cualquier CRL del mundo demuestra validez. Una CRL firmada hace 30 días con nextUpdate vencido no se convierte en actual gracias a su firma. Los relojes deben ser coherentes y se debe decidir tolerancia explícita.

Ejemplo local: I emite a H con serial aleatorio s. Crea CRL A válida entre hoy-1h y hoy+1d; sin s, resultado no listado. Crea CRL B con s y hora de revocación anterior al momento de comparación; resultado revocado. Crea CRL C con s, firma válida, nextUpdate anterior a ahora: evidencia expirada, no utilizable como comprobación fresca. Crea una CRL de otra CA: firma/identidad no aplicable. No hay necesidad de acceder a ninguna URL.

## OCSP

En RFC 6960 (R155), CertID identifica al certificado mediante algoritmo hash, issuerNameHash, issuerKeyHash y serial. Una respuesta exitosa BasicOCSPResponse lleva ResponseData firmado, algoritmo, firma, y puede contener certificados de respuesta. Cada SingleResponse incluye CertID, certStatus (good, revoked o unknown), thisUpdate, nextUpdate opcional. producedAt fecha la producción de la respuesta. revoked puede incluir tiempo y razón. Un estado good indica que el respondedor no conoce revocación para ese identificador según la semántica del protocolo; no prueba por sí solo que la hoja fue emitida legítimamente o que es válida temporalmente.

Verificación: comprobar resultado exitoso, identidad del certificado consultado, frescura, firma y autorización del respondedor. Puede responder la propia CA o un delegado autorizado con EKU OCSPSigning conforme a las condiciones del estándar (el laboratorio solo usa CA directa). issuerKeyHash se calcula sobre los bits de la clave pública del emisor según el formato definido, no sobre el PEM completo. El hash de CertID no se confunde con el algoritmo de firma de la respuesta. Una respuesta para otro serial o emisor es irrelevante aunque auténtica.

OCSP tradicional puede añadir dependencia de red y revelar a un tercero qué certificado se consulta. El stapling permite que el servidor TLS transporte evidencia OCSP firmada y vigente, reduciendo algunas consultas directas. Si una política exige staple (por ejemplo, TLS Feature del RFC 7633), el consumidor debe implementar ese requisito; su soporte no es universal. No asumas que todos los navegadores o clientes siguen la misma política. Aquí las respuestas se generan y comprueban offline, no hay transporte de stapling.

## Hard fail, soft fail y operaciones

| Evidencia | Interpretación | Acción en un servicio de riesgo alto |
|---|---|---|
| Revocado, firma correcta, vigente | No autorizar ese certificado | Bloquear, investigar y sustituir |
| No listado/good auténtico y vigente | Estado aceptable dentro del ámbito | Continuar otras validaciones |
| Unknown | No se conoce estado | Aplicar política explícita, no transformar a good |
| Timeout o servicio no disponible | Falta de evidencia | Reintentos limitados, alerta, política de continuidad acordada |
| Firma inválida o CertID distinto | Evidencia no auténtica/aplicable | Rechazar evidencia |
| Información obsoleta | No acredita vigencia actual | Renovar evidencia y alertar |

Hard fail evita aceptar un estado no comprobable pero puede interrumpir servicio al caer la infraestructura de estado. Soft fail tolera ciertas faltas de disponibilidad pero puede aceptar un certificado revocado; no debe ser un default inadvertido en una API de alto impacto. Define el comportamiento por contexto, no mezcles «respuesta inválida» con «no disponible». La política de certificados cortos, rotación automatizada y eliminación de autorización local reduce algunas ventanas de riesgo, pero no sustituye todos los mecanismos de revocación.

Cuando una clave privada de hoja se compromete: inventariar dónde está instalada, aislarla, generar otra clave, obtener nuevo certificado, desplegar atomicamente y validar, revocar el anterior conforme a la CA y revisar accesos. Si se compromete una intermedia, el alcance es mucho mayor: responder sobre toda la jerarquía e identidades afectadas. Registrar dueños, fingerprints, no secretos, hora, cambios, prueba de restauración.

[Laboratorio F](laboratorios/F-revocacion.md): objetos X.509 reales firmados por I y comprobadores didácticos acotados. Los resultados no implementan CRL DP/delta, respondedor delegado, autorización completa, nonce OCSP, producedAt completo o recuperación de red. No se presentan como un validador de revocación listo para producción. [P](laboratorios/P-openssl.md) añade la comprobación real de OpenSSL con CRL explícita y casos de rechazo.

Siguiente: [automatización de emisión](08-acme.md).
