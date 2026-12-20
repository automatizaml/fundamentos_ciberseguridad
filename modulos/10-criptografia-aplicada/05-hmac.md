# 10.5 — MAC, HMAC-SHA-256 y autenticación de mensajes

[Índice](README.md) · [Anterior](04-integridad.md) · [Siguiente](06-aes.md)

**Objetivos:** derivar HMAC de dos pasadas, explicar normalización de clave, encuadre, comparación y replay. Reproducir vector estándar y control negativo. R132, R131.

## 1. Construcción y propiedades

Para hash H de bloque B y salida L (SHA-256 B=64 bytes, L=32), se prepara K0: si |K|>B, reemplazar K por H(K); luego rellenar a B bytes con ceros. Si |K|≤B, solo relleno. Definir ipad = 0x36 repetido B veces y opad = 0x5c repetido B veces. El XOR ocupa B bytes.

$$
HMAC_K(M) = H((K_0\oplus opad)\,||\, H((K_0\oplus ipad)\,||\,M))
$$

H interior recibe un bloque derivado de la clave y el mensaje, produce L bytes. Exterior recibe bloque derivado con constante distinta concatenado con el resultado interno. Separan roles y enmascaran estado interior. El MAC no es `SHA256(K||M)`, no es cifrado, no es firma pública. HMAC tiene análisis criptográfico específico; su garantía no equivale literalmente a resistencia de colisión del hash sin más. Una clave de 32 bytes aleatorios es una elección razonable para HMAC-SHA-256 en muchos diseños; clave corta de texto previsiblemente elegida no hereda 256 bits de seguridad. Reutilizar una misma clave para cifrar y MAC rompe separación de dominios.

Caso público RFC 4231: K = veinte bytes 0x0b, M=ASCII «Hi There». K0 tiene 20 valores 0x0b y 44 ceros. XOR con ipad da al comienzo 0x3d, seguido del relleno 0x36; con opad, 0x57 y 0x5c. Resultado:
```text
b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7
```
La función formula de [mac.py](codigo/mac.py) reproduce ambas pasadas para entradas públicas; la interfaz real usa hmac.digest. Las librerías de hash se inicializan/actualizan eficientemente. Nunca imprimir claves ni estados dependientes de clave en aplicación real.

## 2. Integridad de estructura: resolver ambigüedades antes de MAC

Supongamos que el emisor concatena tenant||id||contenido sin separadores. (ab,c) y (a,bc) generan abc, mismo hash/MAC incluso sin romper algoritmo alguno. Un delimitador `|` no resuelve si los datos pueden contenerlo o si hay normalizaciones ambiguas. En el modelo se serializa una secuencia de campos con prefijo de longitud big endian de cuatro bytes:

| Campos | Bytes hex |
|---|---|
| ab, c | 00000002 6162 00000001 63 |
| a, bc | 00000001 61 00000002 6263 |

Antes de los campos va una etiqueta de dominio y versión (también con longitud). El timestamp va en 8 bytes big endian, los campos de texto especifican codificación o emplean bytes. El emisor y receptor tienen orden exacto y límites de tamaño. Un campo vacío se distingue de no tener campo. Rechazar versión desconocida; no probar todos los algoritmos en fallback. Para webhooks de proveedores reales, seguir bytes, formato, secretos y algoritmos que prescribe el protocolo; no imponer el framing de aula.

## 3. HMAC y replay son controles distintos

Un receptor confronta el tenant esperado, versión, longitud y ventana temporal; compara etiqueta calculada con etiqueta recibida usando `hmac.compare_digest` de bytes de longitud fija, no un simple `==` cuya implementación puede finalizar ante primer error. La comparación reduce un vector de timing, no garantiza toda la ruta libre de canales laterales. Un atacante que captura un mensaje legítimo lo puede repetir sin modificar el MAC. Se necesita identificador único autenticado y almacenamiento de idempotencia; el MAC por sí solo no certifica frescura.

En el modelo Receiver se conserva (id dentro del tenant) en una colección y se rechaza el segundo uso; tiempo sintético now y ventana ±60 s. Una etiqueta inválida no consume id. El modelo es secuencial y acotado a 128 entradas. Una implementación con cuatro workers requiere restricción única transaccional tenant+event_id y coordinación con el efecto del evento; no basta caché en un worker. Dos solicitudes simultáneas pueden pasar si comprobar y registrar no es atómico. La política de reintentos legítimos distingue mismo evento ya procesado (respuesta idempotente) de mismo id con payload diferente (alerta). Expirar el registro solo cuando ya no sea aceptable por ventana y contrato; reloj UTC sincronizado, tolerancia fundada, tratamiento de timestamp futuro. Evitar datos personales en id.

```mermaid
flowchart TD
 I[Recibir bytes y metadata] --> L[Validar límites, perfil y tenant]
 L --> M[Calcular HMAC y comparar]
 M -->|inválido| F[Rechazo uniforme]
 M -->|válido| T[Comprobar ventana e idempotencia atómica]
 T -->|repetición| R[No repetir efecto]
 T -->|nuevo| E[Aplicar efecto y confirmar]
```

## 4. Separación de autenticación e identidad

Un MAC certifica que un poseedor de K generó etiqueta bajo condiciones del esquema. Si A y B comparten K, B puede crear etiquetas atribuidas a A; no hay no repudio entre ellos. Para auditoría o firma de contratos, gestionar firma asimétrica y evidencias, claves de cada firmante y confianza (módulo 12). HMAC tampoco protege payload de miradas; HTTP/TLS o AEAD según capa y amenaza. Las etiquetas MAC pueden ser públicas, pero no se deben registrar todas por defecto si facilitan correlación.

**Práctica:** [10-C](laboratorios/10C-hmac.md), verifica RFC y crea evento sintético, cambia payload/tenant/tiempo y etiqueta, repite el válido. Explica cómo diseñarías rotación por kid y ventana de aceptación limitada, sin revelar la clave ni instalar webhook público. Referencias R132 y R148 (vectores).
