# Anexo F — Recetas de diagnóstico criptográfico

[Índice](../README.md)

Usa exclusivamente cada programa de aula, no claves ni datos productivos. Cada receta organiza evidencia, hipótesis, comprobación y acción. Ninguna requiere red, cambio de configuración o acceso de terceros.

| Síntoma | Hipótesis | Comprobación en laboratorio | Decisión y evidencia |
|---|---|---|---|
| SHA-256 distinto entre plataformas | salto, BOM, Unicode, texto frente bytes | [10-A](../laboratorios/10A-sha.md), hash de abc y abc+LF | Comparar bytes y versión, no normalizar después de firmar |
| Hash coincide, pero procedencia dudosa | referencia manipulable | [10-B](../laboratorios/10B-integridad.md), modificar copia y recalcular | Proteger manifiesto con canal autenticado; documentar frontera de confianza |
| SHA3-256 distinto de Keccak | dominio/padding | [10-O](../laboratorios/10O-representacion.md), vector SHA3 abc | Fijar algoritmo/variante y longitud; no fallback |
| Verificador HMAC falla entre lenguajes | serialización, codificación o etiqueta | [10-C](../laboratorios/10C-hmac.md), framing de ab,c y a,bc | Vector compartido y representación exacta; no log de clave |
| Evento auténtico repetido | ausencia de idempotencia | receptor acepta primero, rechaza siguiente | Persistir índice único y efecto transaccional; no volver a ejecutar |
| Vector AES incorrecto | orden de estado, XOR o campo | [10-D](../laboratorios/10D-aes.md), comparar SubBytes y columna | Aislar primer estado distinto; uso real por biblioteca |
| Ciphertext muestra patrones | ECB de mensajes | [10-E](../laboratorios/10E-modos.md), bloques públicos | Migrar a AEAD con formato y validación explícitos |
| Vector GCM falla | longitudes, bit order, tag | [10-F](../laboratorios/10F-ghash.md), revisar H,Y2,T | Comparar con vector normativo; no implementar GCM propio |
| Perfil ChaCha incompatible | variante nonce o longitudes LE | [10-G](../laboratorios/10G-chacha.md), quarter-round y MAC | Verificar RFC 8439, versión, nonce 96 bits; usar AEAD |
| InvalidTag al leer sobre | AAD/clave/nonce/bytes distintos | [10-H](../laboratorios/10H-aead.md), cambio controlado de tag y tenant | Rechazo uniforme, investigar metadata y origen autorizado |
| Contador vuelve a 0 tras reinicio | estado perdido o clonado | [10-I](../laboratorios/10I-nonce.md), modelo simbólico | Bloquear escritura con clave anterior y aplicar plan seguro de nueva clave/epoch |
| Dos procesos derivan claves distintas | transcript/labels divergentes | [10-J](../laboratorios/10J-hkdf.md), info/salt | Fijar framing, roles y perfiles; no imprimir secretos |
| Verificación de contraseña lenta/falla | KDF y límites de recursos | [10-K](../laboratorios/10K-passwords.md), perfil normal y rechazo de enorme | Medición autorizada con sintetizados, ajustar concurrencia y migrar, no degradar silenciosamente |
| RSA no acepta documento largo | capacidad OAEP | [10-L](../laboratorios/10L-rsa.md), capacidad 190 bytes | Usar estándar híbrido con DEK, no segmentar arbitrariamente RSA |
| Retirada rompe restauración | dependencias de KEK olvidadas | [10-N](../laboratorios/10N-envelope.md), pendiente y retirada simulada | Validar inventario de copias y ensayo recuperación antes de retirar |
| API/KMS o login bajo restricción de recursos | volumen, latencia y presupuesto | [10-P](../laboratorios/10P-presupuesto.md), casos teóricos | Medir p95, colas, memoria libre, criptoperiodo e identidad; definir fallo cerrado |
| Intercambio no confirma identidad | acuerdo sin autenticación | [10-M](../laboratorios/10M-ecdh.md), dos pares locales | Seleccionar protocolo autenticado, comparar transcript, garantizar confianza |
 
**17 recetas**, no pruebas adicionales. No probar síntomas sobre servicios ajenos. La decisión de cambiar claves, borrar archivos, retirar KEK o migrar producción requiere autorización, backup, rollback y verificación separada.
