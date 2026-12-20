# 10.15 — Cifrado de sobre: DEK, KEK, AES-KW, KMS y rotación

[Índice](README.md) · [Anterior](14-x25519.md) · [Siguiente](16-operacion-saas.md)

**Objetivos:** diseñar almacenamiento cifrado por objeto; entender AES Key Wrap, envoltura y contexto; justificar rotación de KEK frente a recifrado, recuperación y privilegios. R142, R145, R124.

## 1. Qué guarda y qué no guarda la base

En un cifrado de sobre, la data encryption key (DEK) protege un objeto mediante AEAD. La key encryption key (KEK) protege esa DEK. Si un operador roba el almacenamiento y obtiene ciphertext+nonce+tag y DEK envuelta, no tiene automáticamente KEK. KEK se mantiene fuera del repositorio, dump y contenedor si el modelo lo requiere: KMS (servicio de gestión de claves) o HSM (módulo hardware y frontera de seguridad con propiedades específicas), con políticas de identidad, auditoría y acceso. KMS puede usar HSM internamente; no confundir un servicio de secretos que entrega claves al proceso con API que realiza unwrap dentro de frontera de claves. En aula KEK se guarda en memoria de Vault, sin garantía HSM, seguridad de memoria o IAM real. No desplegar Vault de aula.

| Campo | Longitud ejemplo | Visibilidad | Regla |
|---|---:|---|---|
| version | entero / identificador | pública | perfil permitido, sin fallback |
| tenant_id, object_id | IDs inequívocos | según clasificación | desde objeto autorizado, AAD |
| kid | ID de versión de KEK | público | política selecciona clave |
| wrapped_dek | 40 bytes | cifrada | AES-KW sobre DEK 32 bytes |
| nonce | 12 bytes | público | nuevo por DEK y mensaje |
| ciphertext + tag | n+16 bytes | cifrada / tag | AEAD |
| object revision | número lógico | público | autenticado si es parte de contrato, no rollback |

AAD de aula liga dominio+tenant+doc; profile versión de datos fija. kid mutable y wrapper pueden cambiar durante rewrap, por eso el kid no integra AAD del cuerpo. Validar kid y versión con catálogo de gestión de claves autorizado; la autenticación de wrapper AES-KW no liga tenant/id ni metadata externa. En producción diseño debe integrar contexto de wrapping soportado por KMS o controlar asociación en metadatos confiables y permisos, y comprobar integridad del objeto contra AAD confiable. El modelo verifica cuerpo antes de rewrap. No inferir que AES-KW por sí solo autentica todo el sobre, ni usar kid proporcionado por usuario para consultar cualquier KEK. Mantenimiento de tags, formato y tamaño estricto de campos; no crear un serializador de sobre genérico inseguro. Se usa dataclass local, no parseo de objetos externos.

## 2. AES Key Wrap por dentro

AES-KW (RFC 3394/SP800-38F) envuelve material de clave en múltiplos de 64 bits de longitud al menos dos unidades de 64 bits. La DEK de 32 bytes se divide en n=4 registros R[1]…R[4] de 64 bits. A inicial es 0xa6a6a6a6a6a6a6a6. En seis iteraciones externas j=0…5 y n internas i=1…n, calcular B=AES_K(A||R[i]); A=MSB64(B) XOR t donde t=n·j+i codificado en 64 bits; R[i]=LSB64(B). Salida A||R[1]…R[n] (n+1)*8=40 bytes. Desenvoltura invierte operaciones recorriendo orden inverso y comprueba valor de integridad A inicial, rechaza si no coincide. Es cifrado autenticado especializado para envoltura con comprobación de 64 bits, no equivalente a AEAD de mensajes con etiqueta de 128 bits y AAD. RFC 5649 define AES-KWP para tamaños que requieren padding. No improvisar padding ni aplicar KW a archivos. El modelo llama a `aes_key_wrap` / `aes_key_unwrap` de biblioteca, no escribe rondas propias.

Para 10.000 documentos de 1 MiB, claves envueltas 400.000 bytes, nonce+tag 280.000 adicionales (0,68 MB decimal de sobre, sin metadata). La cantidad de llamadas KMS importa más que bytes: si se envuelve por documento nuevo y se desenvuelve por lectura sin caché, el número de operaciones es igual a escrituras+lecturas. Usar cache de DEK puede mejorar latencia pero aumenta material vivo en memoria y dificulta revocar acceso. TTL y capacidad limitados, aislamiento por tenant, invalidación/revocación, no cache en logs/Redis indiscriminado. Medir latencia de llamadas y disponibilidad, no fijar política solo por costo.

## 3. Rotación frente a recifrado

Rotar KEK: crear nueva versión v2, usar solo v2 para nuevas envolturas, mantener v1 para unwrap de registros existentes. Rewrap de documento: leer metadata, unwrap DEK bajo v1 con permisos, verificar AEAD con contexto esperado, wrap misma DEK bajo v2, persistir metadata de manera atómica/cas, cuerpo y nonce permanecen idénticos. No volver a cifrar el cuerpo ni a generar tag usando mismo nonce y clave. La DEK puede rotarse separadamente: descifrar autenticado con vieja DEK, generar DEK y nonce nuevos, recifrar y actualizar el objeto y versión, administrar cachés/copia. Si DEK ya fue comprometida, rewrap no restablece confidencialidad del ciphertext antiguo. Si KEK fue comprometida y se presume que atacante copió envolturas antiguas, rewrap no basta para secreto de esas copias: plan de incidente, recifrado para futuro, revocación y análisis de exposición histórica.

```mermaid
flowchart TD
 V1[KEK v1: lectura]
 V2[KEK v2: nueva escritura]
 V1 --> X[Unwrap DEK]
 X --> A[Validar cuerpo y contexto]
 A --> W[Wrap misma DEK bajo v2]
 V2 --> W
 W --> CAS[Actualizar kid y wrapper atómicamente]
 CAS --> I[Inventario y prueba restauración]
 I --> RET[Retirar v1 solo si no hay dependencias]
```

En batch real, cursor con estado durable, idempotencia, reintentos acotados, no registrar DEK, compare-and-swap sobre versión/ciphertext del objeto. Si el ciphertext cambió entre lectura y write, no escribir wrapper viejo, repetir con nuevo registro. Tener indicador por tenant, métricas de filas pendientes y fallos, plan de rollback que no reintroduzca nonce/clave reutilizada. `Vault.retire(kid,remaining)` modelo confía en inventario externo completo, solo valida cero; no simula restauraciones. Antes de destruir clave v1 evaluar snapshots, copias offline, réplicas, retenciones, dependencias de auditoría, custodia/exportación permitida, tiempos de recuperación. Destrucción irreversible puede hacer información irrecuperable. Simulación no realiza cambios a ninguna KMS real.

## 4. Separación de deberes y granularity

KEK global para todos los tenants simplifica operación pero su compromiso afecta muchas DEK. KEK por tenant reduce blast radius y permite planes diferentes, aumenta administración y costo; no otorga autorización automáticamente. Cifrado por objeto con AES-GCM, DEK generada una vez, AAD tenant+doc+versión; RLS o autorización central verifica acceso antes de solicitar unwrap. El administrador de bases no debería tener permiso KMS; servicio de backup no debe requerir descifrar cada documento para copiarlo si solo custodia, pero restauración requiere acceso controlado y autorizado. Auditoría de KMS registra identificador, operación, estado y caller (según privacidad y acceso), jamás claves. Una identidad que puede solicitar unwrap para todos los tenants es riesgo aun con cifrado por tenant; limitar scope, gates y alertas.

**Práctica [10-N](laboratorios/10N-envelope.md):** crea dos objetos de aula, rota KEK temporal, rewrap uno, compara cuerpo/nonce, invalida tenant, rechaza retirar con pendientes; explica por qué una restauración anterior necesita v1. R142, R145, R124.
