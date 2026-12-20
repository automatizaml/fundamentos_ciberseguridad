# 19. SLH-DSA: firmas hash-based sin estado y árboles de autenticación

**Objetivo:** diferenciar enfoque hash-based respecto a retículos, entender composición FORS/WOTS+/XMSS/hiperárbol y coste en tamaño. FIPS 205 (R189).

## 1. Idea de autenticación por funciones hash

Una función hash de salida fija y propiedades apropiadas puede construir mecanismos de firma mediante cadenas de hashes y raíces Merkle. Conceptualmente una firma one-time basada en preimágenes publica compromisos hashes de valores secretos; revelar elementos seleccionados permite verificar mediante hash pero reutilización fuera de protocolo perjudica seguridad. No generar claves caseras ni intentar ataques/reconstrucción de secretos; el módulo examina principios y prueba SLH-DSA real con biblioteca CLI. WOTS+ (Winternitz One-Time Signature Plus) representa mensaje como dígitos base w y checksum, firma mediante estados de cadenas de hash en posiciones según dígitos; verificador completa cadenas hasta compromisos públicos. Los detalles de hashes con direcciones, masks y checksum son críticos y especificados, no usar un hash iterado simple como sustituto.

Un árbol Merkle resume claves/hojas de autenticación: cada nodo computado hash de hijos y dominio/contexto; con prueba de camino se reconstruye raíz pública sin distribuir todas hojas. XMSS utiliza WOTS+ en hojas con ruta de autenticación; sistemas stateful (XMSS/LMS) requieren administración irreversible de índice de firma, no restaurar backups que reutilicen posiciones. SLH-DSA es stateless: combinación de FORS (Forest of Random Subsets), WOTS+, árboles XMSS y un hypertree, selección por digest/direcciones y pseudorandomness conforme a FIPS. No confundir el árbol Merkle de aula (solo integridad de logs) con implementación criptográfica SLH. Sin estado mutable de índice por cada firma significa no requiere el contador stateful típico, no implica claves sin custodia, riesgo de reutilización arbitraria de semillas o ausencia de restricciones.

## 2. Flujo de alto nivel

FIPS 205 utiliza n (longitud base, 16/24/32 bytes en conjuntos), altura total h, número de capas d, parámetros FORS (k árboles y altura a) y WOTS+ (longitud dependiente de n y w). Clave privada contiene SK.seed, SK.prf, PK.seed y PK.root; pública PK.seed||PK.root. La raíz del hypertree está vinculada a las semillas y funciones especificadas. Cada función utiliza direcciones y contexto codificado para separar roles/posición. No reemplazar todas con SHA256 concatenado sin separación de dominio. 

Firma: generar R, aleatorizador/valor pseudoaleatorio ligado al mensaje y datos según variante, usar digest H_msg(R,PK.seed,PK.root,M) para obtener digest de FORS e índices de árbol/hoja. FORS firma digest mostrando valores y caminos de autenticación en bosque de árboles; verificador reconstruye raíz FORS. Esa raíz se firma mediante WOTS+ en capa inferior del hypertree y caminos XMSS; sucesivas capas firman raíces anteriores hasta raíz superior esperada. Firma contiene R, componente FORS y firmas/caminos del hypertree. Verificación recalcula digest e índices, reconstruye pública FORS y raíz de cada capa y compara con PK.root. No hay negociación de secreto, no cifra el mensaje. FIPS define funciones específicas SHA2 o SHAKE y variantes de contexto/prehash; no intercambiar funciones sin cambiar conjunto.

Tamaño conceptual: n bytes de R + k(a+1)n bytes FORS + (h + d*len)n bytes hypertree, donde len es cantidad de elementos WOTS+ según parámetros. Para comprender crecimiento, aumentar altura/árboles o n implica más elementos; los perfiles "s" optimizan tamaño de firma con otros costes, "f" orientan a mayor velocidad de firma con más bytes. No asumir velocidad en general sin medir plataforma/implementación. 

## 3. Comparativa de tamaños

| Familia SLH-DSA (SHA2 o SHAKE) | Pública bytes | Privada bytes | Firma s bytes | Firma f bytes |
|---|---:|---:|---:|---:|
| 128 (categoría 1) | 32 | 64 | 7856 | 17088 |
| 192 (categoría 3) | 48 | 96 | 16224 | 35664 |
| 256 (categoría 5) | 64 | 128 | 29792 | 49856 |

Datos FIPS 205 de representaciones crudas. Las públicas son compactas pero firmas mucho más grandes que clásicas y ML-DSA. SLH-DSA-SHA2-128s: 7856/64≈122,75 veces la firma Ed25519, 2,37 veces ML-DSA-65 (distintas categorías, no comparar como equivalentes de seguridad). SLH-DSA-SHA2-128f 17088 bytes, hex PDF 34176 caracteres solo firma. Si un CMS inserta cert/timestamp, reserva debe superar todo DER. Para IoT o API de alta carga, tamaño y coste pueden ser relevantes; para evidencia duradera, diversidad de hipótesis (hash-based frente a retículos) puede motivar análisis conjunto con compatibilidad. No es una recomendación universal de combinación de ambos.

## 4. Práctica de biblioteca

El programa pq_firma.py prueba SLH-DSA-SHA2-128s, SHA2-128f y SHAKE-128s (tres perfiles reales; los demás solo se estudian). Genera privadas de aula en temporal restringido y públicas mediante OpenSSL genpkey/pkey, firma bytes sintéticos con pkeyutl -sign -rawin, verifica con pública y prueba cambio de dato, firma alterada y pública ajena. No imprime privadas, no usa semillas fijas de generación, no exporta a archivos de curso. Observa 7856, 17088 y 7856 bytes respectivamente. No prueba seguridad formal ni velocidad representativa, ni implementación en dispositivo móvil, ni certificación de WOTS+/FORS.

**Preguntas:** ¿por qué "stateless" no significa que podamos copiar claves a cualquier entorno? ¿por qué firma hash-based difiere de firmar digest mediante RSA? ¿qué ocurre si validador no soporta el OID de firma en CMS aunque operación pkeyutl funcione? [S](laboratorios/S-pq-firma.md) y [O](laboratorios/O-merkle.md).

Siguiente: [arquitectura y migración](20-migracion.md).
