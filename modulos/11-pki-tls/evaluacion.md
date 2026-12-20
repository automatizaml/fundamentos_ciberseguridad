# Evaluación del módulo 11 (100 puntos)

Realiza en entorno local propio. Entrega un archivo Markdown con respuestas, diagramas, metadatos de pruebas y decisiones. No incorpores claves, archivos de certificados productivos, DNS ni credenciales reales. La nota recomendada de dominio es 75/100 y no tener fallos críticos de confianza o autorización.

## I. PKI y X.509 (25 puntos)

1. (5) Dibuja una jerarquía raíz/intermedia/hoja. Identifica ancla, firma de CA, clave de hoja y por qué enviar raíz no cambia confianza.
2. (5) Decodifica el TLV 30 06 02 01 03 04 01 41. Especifica tag, longitud, offsets y valor de hijos. Indica si eso valida X.509.
3. (5) Compara BasicConstraints, KU, EKU, SAN, AKI/SKI. Explica pathLen de la intermedia 0.
4. (5) Ejecuta C y D: CSR correcta, una CSR no permitida, dos rutas rechazadas; explica por qué los errores no son iguales.
5. (5) Predice resultados de referencias portal.test, api.portal.test, a.b.portal.test, 127.0.0.1 para SAN DNS:*.portal.test + IP:127.0.0.1. Contrasta con modelos y biblioteca.

## II. Estado y emisión (15 puntos)

6. (7) Define qué se comprueba para CRL válida y OCSP aplicable. Registra tres estados del laboratorio F y decisión ante timeout en una API sensible.
7. (5) Dibuja estados ACME y distingue clave de cuenta, clave de hoja, CSR, autorización y finalize. Describe riesgo de credencial DNS global.
8. (3) Propón una alerta y plan de renovación: dueño, plazo, comprobación del endpoint efectivo y acción ante fallo.

## III. TLS interno (30 puntos)

9. (5) Lee registro 16 03 03 00 04 01 00 00 00, explica valores y por qué no prueba TLS 1.2. Distingue registro/mensaje/TCP.
10. (8) Dibuja full handshake TLS 1.3 y señala qué partes se cifran, cuándo se valida la ruta, qué firma CertificateVerify y qué verifica Finished.
11. (7) Explica derivación Early/Handshake/Master, dos traffic secrets y separación de claves. Reproduce vector I y etiqueta finished. Calcula nonce con IV 12 bytes terminado en aabb y secuencia 0x0102.
12. (5) Compara TLS 1.2 ECDHE y TLS 1.3, PFS, negociación y reanudación PSK. ¿Por qué 0-RTT no es apropiado para firmar/pagar?
13. (5) Ejecuta H/J y L. Describe SNI, SAN, ALPN, Host y qué comprueba cada uno.

## IV. Aplicación a infraestructura (30 puntos)

14. (8) Ejecuta HTTPS local O con Python y curl (OpenSSL si disponible) y P con positivo y tres negativos. Distingue qué se verificó y qué no. Si falta herramienta registra evidencia parcial.
15. (7) Ejecuta K: permite A/read y deniega B/read y A/delete. Contrasta con mTLS cliente ausente. Explica por qué TLS no implementa RLS.
16. (10) Diseña el SaaS de lección 16. Diagrama de enlaces, matriz identidad/ancla/autorización, inventario y plan de rotación. Incluye controles para terminación edge y upstream.
17. (5) Entrega runbook de pérdida de clave y fallo de renovación, evidencia positiva/negativa y rollback seguro.

No aprobar aunque la suma alcance 75 si la propuesta confía en raíz enviada por tercero, usa verificación desactivada, acepta cliente autenticado para cualquier tenant, imprime privadas, usa 0-RTT para una operación sensible sin mitigación y análisis, o afirma despliegue que no se probó. Corrige y repite evidencia.
