# Anexo F — 24 recetas de diagnóstico por evidencia

[Volver al módulo](../README.md). La primera operación siempre es conservar el original sin alterarlo, documentar versión/política y trabajar sobre copia sintética propia. Nunca corregir una falla desactivando verificaciones. Todos los comandos son wrappers de aula ya ejecutados o referencias a pruebas; no aceptan documentos de terceros. Los síntomas restantes son criterios de diseño, no diagnósticos concluyentes.

| Síntoma | Prueba local | Interpretación y decisión |
|---|---|---|
| Falla RSA-PSS con misma pública | `python3 -B codigo/pss.py` | Comparar longitud, hash, MGF y saltLength, no probar parámetros al azar. |
| ECDSA cambia de longitud | `python3 -B codigo/ecdsa_formato.py` | DER variable frente a r∥s de ancho fijo; no concatenar DER. |
| Ed25519 no coincide con vector | `python3 -B codigo/edwards.py` | Confirmar variante exacta, bytes y semilla pública del vector, nunca privada real. |
| JSON visualmente igual falla | `python3 -B codigo/canon.py` | Comparar codificación, orden, duplicados y dominio; restringir perfil. |
| JWS de algoritmo distinto | `python3 -B codigo/jws.py` | Política fuera del mensaje; rechazar alg no autorizado incluso si firma válida. |
| Firma verificada pero identidad equivocada | `python3 -B codigo/pki_firma.py` | Ruta no equivale a autorización; verificar vinculación explícita e identidad. |
| SignerInfo detached no verifica | `python3 -B codigo/cms.py` | Obtener contenido exacto; no normalizar ni reconstruir bytes. |
| Certificado asociado fue cambiado | `python3 -B codigo/cades.py` | Exigir ESS y certificado esperado; no confiar en certificados embebidos sin ancla. |
| PDF con firma y texto modificado | `python3 -B codigo/pdf_firma.py` | Correlacionar ByteRange y revisión; rechazar alteración en fixture estricto. |
| PDF indica firma válida pero certificado sin validar | `python3 -B codigo/pdf_firma.py` | Separar informe matemático de cadena y política. Revisar alcance de pdfsig. |
| PDF con una revisión nueva | Lecciones 09–10, laboratorio J | No concluir automáticamente manipulación ilícita ni legalidad; analizar cambio, DocMDP y todas las firmas con validador competente. |
| Nivel PAdES no identificable | Lección 10 | Verificar B-B, timestamp, evidencia de validación y archive timestamp como requisitos acumulativos, no por etiqueta. |
| RFC 3161 rechaza nonce | `python3 -B codigo/timestamp.py` | Comparar respuesta con solicitud original completa; no regenerar nonce para validar. |
| RFC 3161 responde pero tiempo dudoso | Lecciones 11–12 | TSA y política de reloj importan; evidencia local no constituye fechado acreditado. |
| Certificado expirado hoy | `python3 -B codigo/validacion.py` | Distinguir tiempo confiable de hoy y evidencia histórica; no asumir inválida toda firma previa. |
| Revocación sin historial | `python3 -B codigo/validacion.py` | Indeterminado si faltan datos; no reemplazar estado desconocido por bueno. |
| Sello de servicio válido, usuario incierto | `python3 -B codigo/evidencia.py` | Sello prueba acto del servicio; evaluar identificación, consentimiento y autorización del actor por separado. |
| Petición repetida creó duplicados | `python3 -B codigo/flujo.py` | Vincular clave idempotente a actor, tenant, digest de payload y transición; transacción única. |
| Merkle root igual pero conteo distinto | `python3 -B codigo/merkle.py` | Checkpoint debe ligar tamaño y dominio; no prueba append-only por sí solo. |
| Exportación contiene un archivo inesperado | `python3 -B codigo/archivo.py` | Validar conjunto exacto, digest, tipo, firma y ancla; tratar discrepancia como incidente. |
| ML-KEM ciphertext alterado de longitud correcta | `python3 -B codigo/pq_kem.py` | Rechazo implícito puede devolver secreto diferente sin error; autenticar protocolo y no inferir éxito por rc. |
| ML-DSA/SLH-DSA ausente en ejecutable | `openssl list -signature-algorithms` | Inventariar objeto real, versión y proveedor; bloquear perfil no disponible en vez de bajar silenciosamente. |
| Solo una firma dual válida | `python3 -B codigo/hibrido.py` | Política AND de aula debe rechazar; negociar capacidad mediante perfil autenticado, no fallbacks implícitos. |
| Tamaño de evidencia supera límite | `python3 -B codigo/migracion.py` | Presupuestar firmas, certificados, timestamps, transporte y retención; medir CPU/memoria por separado. |

## Expediente de diagnóstico

Conservar digest del original, identificador inmutable, evidencia de versión y formato, fecha de evaluación y fuente de tiempo, parámetros, política y ancla, resultados separados (matemática, identidad, tiempo, autorización, conservación), estado válido/inválido/indeterminado por regla y evidencia faltante. Registrar resultado de la corrección en una nueva revisión; no sobrescribir el original ni su evidencia previa.
