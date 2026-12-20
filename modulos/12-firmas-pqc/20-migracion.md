# 20. Criptoagilidad, integración de firma y transición postcuántica

**Objetivo:** crear plan de evolución técnica y operacional de un SaaS documental sin perder evidencia histórica o debilitar seguridad. NIST IR 8547 final, SP 800-227, FIPS 203/204/205 (R186–R190).

## 1. Inventario criptográfico

No basta una lista de algoritmos de OpenSSL. Inventariar cada activo, protocolo, finalidad, datos, propietarios, dependencias, librerías y versiones, CA/proveedor, claves y duración (sin privadas), algoritmo y parámetros, formatos (CMS/PDF/JWS/TLS, backup), clientes externos, horizonte de confidencialidad/evidencia, capacidad de actualización, restricciones jurídicas y prueba de interoperabilidad. Un servidor puede usar TLS 1.3 ECDHE clásico, cadena ECDSA, PDF ECDSA de prestador, HMAC de webhooks, cifrado de almacenamiento AES y KMS RSA para wrapping; todos tienen ciclo distinto. Priorizar establecimiento de claves para datos que permanecen secretos, firmas/certificados para evidencia de muchos años, actualizaciones no fáciles y migraciones de terceros. Registrar algoritmo de firma de CA aparte del de hoja, de handshake y de sello de documento. 
Plan de tres horizontes: (i) conocer dependencias y medir cobertura de inventario, corregir fallos actuales, versionar perfiles y exportar evidencias, (ii) staging autorizado con bibliotecas/vehículos de certificación compatibles, medir interoperabilidad y tamaño, ensayar rekey/renovación y negativa de downgrade, (iii) desplegar por grupos de riesgo con criterios, seguimiento, retiro controlado de algoritmos vulnerables según política y validación de archivos históricos. Definir procedimientos para no degradar políticas ante un cliente incompatible. No implementar PQ propia ni declarar «quantum safe» sin análisis extremo a extremo.

## 2. Comparar transición de firma y de enlace

| Control | Clásico actual (ejemplo) | Evolución evaluada |
|---|---|---|
| TLS edge↔usuario | TLS 1.3 con ECDHE, CA clásica | Grupos KEM/híbridos estandarizados cuando biblioteca y cliente soporten |
| mTLS servicio | Certificados y firmas clásicas | Cadena y autenticación PQ/híbrida según perfiles |
| Firma PDF | CMS/PKI clásica compatible | Proveedor, OID y formato interoperable, política de múltiples firmas y preservación |
| Sello de auditoría | Ed25519 local/servicio | Política dual o perfiles reconocidos con checkpoint y control de claves |
| Cifrado de datos | AEAD y envelope encryption | Analizar componente asimétrico de wrapping/KEM y rotación, mantener AEAD adecuado |

Los proveedores OpenSSL 3.5 anuncian algoritmos KEM híbridos, pero listado de algoritmo no prueba TLS ni interoperabilidad X.509/CMS/PAdES. La demostración pq_kem.py solo KEM individuales y hibrido.py solo firma dual local. Combinadores KEM requieren protocolo reconocido que vincule identidades, transcript, ambos secretos y algoritmo, protección contra downgrade, validación y precondiciones de seguridad; no concatenar claves manualmente para producción. Para migración de firmas, exigir ambos resultados según política y formato; verificador que espera protección PQ no acepta firma clásica aislada y llama a resultado «dual». Se puede mantener soporte de validación histórica para documentos emitidos bajo otra política, sin permitir nueva firma legado. Auditar qué política corresponde por fecha y evidencia.

## 3. Capacidad cuantitativa

Ejemplo de portal de 1000 documentos diarios, dos firmas cada uno, 365 días: 730.000 firmas. Comparación del componente firma simple, sin certificados/DER/time stamps/documento/replicación.

| Algoritmo | Bytes/firmante | Bytes/año, firmas crudas |
|---|---:|---:|
| Ed25519 | 64 | 46.720.000 |
| RSA-PSS 2048 | 256 | 186.880.000 |
| ML-DSA-44 | 2420 | 1.766.600.000 |
| ML-DSA-65 | 3309 | 2.415.570.000 |
| SLH-DSA-SHA2-128s | 7856 | 5.734.880.000 |

Calcular overhead de firma dual Ed+ML-DSA-44 (2484*730000=1.813.320.000 bytes, antes de envoltorios). Base64 con padding añade hasta ~1/3; en PDF hex 2*bytes. Certificados PQ y timestamp pueden sumar mucho, y los placeholders de firma deben dimensionarse por peor caso del conjunto certificado/chain/atributos. En una arquitectura de backups con tres copias, multiplicar almacenamiento efectivo y sumar documentos, índices y paquetes, no solo tamaño de firma. Estimar p95/p99 de firma/verificación, throughput, CPU, memoria, concurrencia, HSM/provider quotas, latencia de red y costo de inspección. Realizar benchmark en hardware destino y perfil, no extrapolar tiempos de unittest. Un costo de 3 kB puede ser pequeño frente a PDF 500 kB, pero carga de sistema de millones de verificaciones y bloques de evidencia puede ser significativa.

## 4. Caso integrador de referencia (inspirado en necesidades de gestión documental)

```mermaid
flowchart LR
 U["Actor autenticado, intención"] --> E["API y edge TLS"]
 E --> P["Autorización + revisión + máquina de estados"]
 P --> O["Objeto inmutable versión y digest"]
 P --> J["Transacción eventos/outbox"]
 P --> S["Servicio de sello o PSC autorizado"]
 S --> T["TSA pertinente"]
 J --> A["Bitácora y checkpoint separado"]
 O --> V["Exportar paquete verificable"]
 T --> V
 A --> V
 V --> R["Verificador independiente"]
```

No asumir confianza automática por usar SaaS. Definir límites: documento en storage cifrado y versionado, DB RLS por tenant, API identifica recurso y actor, roles de soporte separados, servicio de firma con privada no exportable y operaciones autorizadas, proveedor acreditado cuando el acto lo requiere, TSL/política y prueba de tiempo, registro seguro y checkpoints, exportación/entrega, auditoría y restauración. Separar firma de servicio y firma individual. Revisar normativa Chile (lección 13) e impacto de datos personales. Establecer criterios de aceptación: bytes original revisado, firma matemática, certificado y estado conforme, contexto, intención, verificación de cambio, política completa, evidencia de entrega y preservación. Si falla TSA o proveedor, estado pendiente o indeterminado, no marcar completo sin evidencia necesaria. Alertar y reconciliar reintentos, no emitir acto duplicado.

Prueba negativa obligatoria: documento modificado; versión obsoleta; actor o tenant ajeno (A→B); key nueva no autorizada; rango PDF incompleto/revisión añadida; ausencia de sello cuando política lo exige; revocación antes de fecha; fallo de restauración; falta firma PQ en política dual; KEM con ciphertext alterado no comparte secreto. Definir qué pruebas se hacen con biblioteca y qué escenarios son modelo. Las demostraciones no despliegan infraestructura, ni custodian secretos productivos, ni certifican cumplimiento.
 
**Proyecto:** entrega diagrama y tabla de activos, matriz jurídica por tipo de documento, perfil de firma y evidencia, plan de pruebas de validación PDF en lectores autorizados, procedimiento de restauración con paquete independiente, plan PQ con capacidad calculada y escenarios, y runbook de pérdida de clave y proveedor indisponible. [Evaluación](evaluacion.md), [soluciones](soluciones.md), [glosario](glosario.md). [U](laboratorios/U-migracion.md) ejercicios. 
Siguiente módulo 13: metodologías de evaluación autorizada. Concluye parte III, criptografía.
