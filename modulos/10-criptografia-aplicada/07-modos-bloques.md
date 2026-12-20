# 10.7 — Modos de bloque: ECB, CBC, CTR, XTS y composición

[Índice](README.md) · [Anterior](06-aes.md) · [Siguiente](08-gcm.md)

**Objetivos:** explicar ecuaciones de encadenamiento, padding y paralelización; identificar propiedades ausentes; justificar uso de AEAD en nuevos protocolos. Referencias R133 (SP800-38A y XTS), R134 (GCM).

## 1. ECB y patrones de igualdad

ECB aplica C_i=E_K(P_i) de forma independiente. Igual P_i con igual clave implica igual C_i, por ser permutación. No necesita IV y permite bloques autónomos: estas ventajas operativas son justamente la debilidad para datos estructurados. El laboratorio usa bloques iguales de letra A, clave pública de cero y solo consulta igualdad de salidas. ECB da [verdadero,verdadero,verdadero]. No convertir en modalidad de almacenamiento. Una llamada de ECB sobre un bloque público puede servir para verificar un vector de AES, no para cifrar objetos.

## 2. CBC: encadenamiento y relleno

CBC usa C_0=IV, y para i≥1:

$$
C_i=E_K(P_i\oplus C_{i-1}),\qquad P_i=D_K(C_i)\oplus C_{i-1}
$$

Necesita un IV que cumpla requisitos del modo (impredecible para encriptación CBC convencional), normalmente se transmite públicamente; la integridad del IV debe protegerse. Si P1=P2, las entradas al cifrador no serán generalmente iguales porque C0 y C1 difieren. Cifrado necesita C anterior, limitando paralelismo; descifrado por bloques es paralelizable con C anterior disponible. Modificar ciphertext afecta reconstrucción del plaintext y, bajo condiciones apropiadas, errores observados pueden revelar información. CBC por sí mismo no autentica. No se implementa ningún ensayo de manipulación de un sistema real.

Padding PKCS#7 para bloque de 16 bytes: r=16−(n mod 16), añadir r bytes de valor r. n=15 → 01; n=16 → dieciséis 10; n=17 → quince 0f. Incluso mensaje vacío añade bloque completo. Validar padding después de autenticar en una composición legacy correctamente especificada. No liberar detalles sobre errores de padding; no intentar arreglar una API legacy con solo ocultar texto del error. Las etiquetas incorrectas deben detener antes de descifrar en un Encrypt-then-MAC bien diseñado. No crear composiciones propias si hay AEAD estandarizada disponible.

## 3. CTR: generar flujo mediante contadores

CTR produce S_i=E_K(counter_i), C_i=P_i XOR S_i. Descifrado repite XOR con S_i. Permite paralelizar y acceso aleatorio, no requiere padding de bloque: truncar al largo del último segmento. Debe impedir reutilizar cualquier bloque de entrada al cifrador en el contexto de esa clave. Según perfil puede haber un prefijo nonce y contador; no asumir que toda API de CTR usa automáticamente nonce de 96 bits + contador de 32. En la biblioteca se recibe un bloque inicial de 128 bits; formato y política dependen del protocolo. Si se repite flujo con la misma clave, la relación entre ciphertexts deja de ocultar información. Es razón para no reiniciar contadores sin garantizar una clave o espacio independiente. Sin autenticación, CTR no verifica cambios.

Ejemplo conceptual con bytes públicos y operación XOR: 0x41 XOR 0x2b=0x6a; para recuperar, 0x6a XOR 0x2b=0x41. El byte 0x2b representa flujo ilustrativo, no clave ni método real. La operación es la misma para cifrar y descifrar porque a XOR b XOR b=a. No usar esto para construir cifrador.

## 4. XTS, cifrado de disco y límites

XTS-AES (SP800-38E) está diseñado para confidencialidad de unidades de datos en almacenamiento, con dos claves AES y tweak derivado de posición. Evita que bloques iguales en ubicaciones distintas típicamente tengan igual ciphertext. Tiene tratamiento de bloques parciales mediante ciphertext stealing bajo las reglas del estándar. No es AEAD para mensajes arbitrarios; no proporciona autenticación general de datos/meta. BitLocker/LUKS/dm-crypt pueden usar mecanismos de disco, dependiendo de configuración y versión. Proteger volumen apagado no protege datos mientras proceso autorizado lee. No ejecutar comandos de cifrado de dispositivo, montar/desmontar volúmenes ni activar modificaciones del sistema en esta unidad.

## 5. Tabla técnica

| Modo | Entrada extra | Padding | Autenticación | Uso en el curso |
|---|---|---|---|---|
| ECB | Ninguna | Bloques completos | No | Vector público y patrón |
| CBC | IV impredecible | Habitualmente PKCS#7 | No | Lectura de legado |
| CTR | Bloques contador únicos por clave | No | No | Modelo de flujo |
| GCM | Nonce único por clave y AAD | No visible al llamador | Sí | AEAD estándar |
| XTS | Tweak por unidad de datos, dos claves | Método específico | No de mensajes | Arquitectura de almacenamiento |

AEAD combina confidencialidad e integridad con contrato bien definido de fallo. Para un documento nuevo, preferir perfil mantenido de AES-GCM o ChaCha20-Poly1305 que satisfaga la organización. Para formatos heredados, inventariar versión, compatibilidad, claves, garantías y plan de migración; nunca habilitar fallback que, al rechazar GCM, pruebe CBC sin autenticación. Una política de unwrap antiguo se selecciona por versión autenticada/confiable y permiso, no por inferencia a partir de error. 

**Práctica [10-E](laboratorios/10E-modos.md):** ejecuta la comparación de tres bloques públicos. Observa que igualdad ya no aparece en CBC/CTR, pero no infieras autenticidad de una comparación visual. Comprueba padding de 0,15,16,17,32 bytes. Explica por qué el IV cero de la demostración es exclusivamente público y fijo, nunca política de producción.
