# Evaluación integradora — 100 puntos

[Volver al módulo](README.md). Entregar un informe reproducible y las salidas no sensibles de las pruebas. Usar exclusivamente datos sintéticos y PKI de aula. Duración orientativa 6–10 horas; no pilotada. Resolver antes de leer las soluciones.

| Ítem | Puntos | Evidencia exigida |
|---|---:|---|
| 1. Firmas y parámetros | 12 | Explicar EMSA-PSS de RSA-3072/SHA-256/salt32, ECDSA DER vs r∥s y Ed25519: comprobar tres firmas, contenido alterado y pública incorrecta. |
| 2. Bytes y protocolo | 10 | Dos documentos JSON semánticamente próximos; comparar bytes, elegir perfil canónico, política JWS y rechazo de duplicados/algoritmo no permitido. |
| 3. Certificados y CMS | 12 | Dibujar cadena, diferenciar propósito, vigencia, revocación y pin; demostrar CMS attached/detached y ESS con caso negativo. |
| 4. PDF y PAdES | 15 | Reconstruir los dos rangos de bytes de laboratorio J y su hueco; demostrar rechazo de contenido modificado y bytes añadidos; representar dos cofirmas y niveles B-B/T/LT/LTA sin declarar conformidad. |
| 5. Tiempo e historia | 12 | Verificar RFC 3161 local con datos y nonce; modelar certificado expirado, revocación posterior y evidencia insuficiente con tres estados. |
| 6. Flujo SaaS | 14 | Diagrama actor/tenant/documento/versión/consentimiento; ejecutar concurrencia e idempotencia. Proponer SQL transaccional, separación de roles, exportación y política ante incidente, sin tocar producción. |
| 7. Postcuántica | 15 | Explicar ML-KEM vs ML-DSA vs SLH-DSA, ejecutar R y S, mostrar rechazo implícito y firmas alteradas; razonar por qué no implementar la primitiva a mano. |
| 8. Preservación y transición | 10 | Ejecutar archivo/Merkle/dual; modelar costo incremental de firma a 1 millón de documentos y plan de transición con dependencia y rollback. |

Mínimo recomendado: 80/100 y ningún defecto crítico. Críticos: aceptar una firma alterada, desactivar cadena para aprobar evidencia, mezclar tenants, afirmar acreditación de TSA propia, aceptar solo una firma en política AND o confundir secreto KEM con firma. Rehacer ítem crítico independientemente del puntaje.

## Entrega

- Versiones, comandos y resumen de resultado de prueba, nunca claves privadas ni secretos.
- Tabla de decisiones que separe validez matemática, identidad, tiempo, consentimiento, integridad de revisión, política y conservación.
- Declarar los supuestos legales y técnicos, la evidencia faltante y los límites de laboratorio. La conclusión de un caso indeterminado no debe ser forzada a válido/inválido.
