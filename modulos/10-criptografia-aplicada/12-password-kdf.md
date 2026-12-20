# 10.12 — Contraseñas: PBKDF2, scrypt, Argon2id y migración de verificadores

[Índice](README.md) · [Anterior](11-hkdf.md) · [Siguiente](13-rsa-oaep.md)

**Objetivos:** modelar ataque offline frente a verificador robado; comprender coste computacional/memoria de tres KDF; justificar parámetros, salt, pepper, PHC, validación y migración. Referencias R138–R140, R143. Esta práctica nunca intenta recuperar contraseñas ni usa listas de palabras.

## 1. El adversario y el problema de almacenar un hash rápido

Una base de usuarios necesita verificar un candidato P sin almacenar P reversible. Al registrar, se genera salt S único y se computa verificador KDF(P,S,parámetros). Se guardan salt, versión/algoritmo, parámetros y resultado. Al autenticar, cargar registro autorizado, aplicar misma codificación y parámetros validados, delegar verificación al backend, comparar en tiempo adecuado. Un atacante con volcado puede ensayar candidatos offline sin rate-limit del servicio. Necesitamos elevar coste de cada intento, además de MFA, limitación de intentos online y protección del volcado.

Salt de 16 bytes generado por fuente criptográfica es elección usual en Argon2id; no secreto, conserva independencia entre registros. Dos usuarios con misma contraseña deben normalmente tener sales distintas, a diferencia de hash rápido donde digest coincide. Salt impide reutilizar una tabla de verificadores precalculados entre múltiples sales pero no añade secreto a contraseña si salt se almacena (correctamente) con registro. Pepper: secreto separado de la base, administrado tipicamente por servicio de claves según diseño. No añadirlo de forma improvisada; rotar pepper puede requerir reautenticación/reinicio de contraseñas, y sin él no se puede verificar. No reutilizar KEK de documentos como pepper.

Una KDF de salida 32 bytes no convierte contraseña de baja entropía en secreto de 256 bits. Si una contraseña es elegida de forma predecible, la dificultad depende de su distribución, más el coste por intento. No estimamos fortaleza de contraseñas humanas por longitud × log₂(alphabet) sin hipótesis de uniformidad. Un verificador no se "desencripta", pero puede verificarse un candidato. Nunca guardar contraseña en log, métricas, debugging, traceback, parámetros de shell ni historial, ni mandar a otro servicio para medir complejidad. Preferir framework de autenticación auditado y no implementar este flujo desde cero en una app real.

## 2. PBKDF2: coste de CPU

PBKDF2 usa una PRF (ej. HMAC-SHA-256). Para producir bloque T_i, i empieza en 1 y se representa uint32 big endian:
$$
\begin{aligned}
U_1&=PRF(P,S||INT32BE(i))\\
U_j&=PRF(P,U_{j-1}),\quad j=2,…,c\\
T_i&=U_1\oplus U_2\oplus\cdots\oplus U_c
\end{aligned}
$$
Concatenar T_i y truncar a dkLen. Para SHA-256, dkLen=32 y c=600000 produce 600000 evaluaciones PRF por derivación; dkLen=64 necesita dos bloques, aproximadamente 1,2 millones, con optimizaciones posibles. Iteraciones aumentan trabajo de CPU, pero poca memoria por candidato; hardware paralelo puede evaluar muchos simultáneamente. Si un perfil requiere compatibilidad FIPS-140, OWASP recomienda actualmente PBKDF2-HMAC-SHA256 con al menos 600000 iteraciones, pero usar algoritmo no convierte entorno en módulo validado FIPS; verificar conformidad del entorno. El coste debe medirse en servidores y revisarse periódicamente. Un ejemplo de laboratorio usa ese c con datos públicos, no recomienda universalmente.

## 3. scrypt: memoria además de cómputo

scrypt (RFC 7914) introduce ROMix y BlockMix construidos a partir de Salsa20/8. Primero PBKDF2-HMAC-SHA256 con iteración 1 expande P,salt a p bloques B[i] de tamaño 128·r bytes; aplicar ROMix a cada bloque; PBKDF2 final mezcla resultados y produce salida. ROMix construye vector V de N estados mediante BlockMix, luego recorre N pasos leyendo posiciones determinadas por `Integerify` del estado, combinando y aplicando BlockMix. Costo de memoria aproximado 128·r·N bytes por instancia ROMix más buffers. Para N=2^17,r=8,p=1 → 128 MiB. N potencia de dos, r y p condicionan memoria/coste; N=2^14,r=8,p=1 da 16 MiB y es solo perfil pequeño de ejemplo acotado, no recomendación actual de producción. No confundir parámetros de scrypt y Argon2.

La memoria dificulta maximizar simultaneidad de intentos y fuerza al hardware a intercambiar memoria/tiempo. No garantiza seguridad contra todas las arquitecturas; existe análisis de time-memory tradeoff. p puede incrementar trabajo y paralelismo, consumo agregado depende implementación. Configurar límites de recursos y concurrencia; la API hashlib.scrypt tiene maxmem y puede rechazar si excede.

## 4. Argon2id: estructura de memoria

RFC 9106 distingue Argon2d (direcciones dependientes de datos), Argon2i (independientes) y Argon2id (híbrido: primeras slices de primera pasada independientes, luego dependientes; concretamente primera mitad de primera iteración como i y resto como d). Argon2id combina atención a canales laterales y resistencia a tradeoffs memoria-tiempo. Parámetros: m en KiB, t número de pasadas, p lanes, tag length, salt, contraseña y opcional secreto/ad. Versión de algoritmo (v=19 decimal, 0x13) forma parte del perfil. No confundir memoria en KiB con bytes/asignación por lane: m es total objetivo, redondeado a múltiplo de 4p por definición, con restricción mínima.

H0 se obtiene con BLAKE2b sobre parámetros y entradas con encuadre; a partir de H0 se inicializan primeros dos bloques de 1024 bytes por lane mediante H' de longitud variable. El área de memoria se divide en p lanes, cada lane en cuatro segmentos (slices sincronizadas). Cada bloque nuevo se produce por una función de compresión sobre bloque anterior y bloque de referencia; la elección de referencia está restringida por pasada, slice y lane; hay componentes de índice dependientes e independientes según variante. Las pasadas posteriores vuelven a llenar memoria (con XOR previo de bloque según versión). Finalmente XOR de últimos bloques de lanes, H' deriva tag. No es simplemente ejecutar SHA256 muchas veces ni reservar memoria sin usar. El coste real depende de ancho de banda, hilos y accesos; optimizaciones de hardware no se predicen solo por GHz.

RFC 9106 ofrece perfiles recomendados de referencia, incluido uno para entornos con memoria limitada (64 MiB, t=3, p=4). OWASP al consultar especifica mínimo Argon2id m=19 MiB, t=2,p=1 como punto de partida de su guía, y otros perfiles con tradeoff. El aula usa 19456 KiB, t=2,p=1 y un segundo perfil m=65536 KiB,t=3,p=1 para mostrar upgrade. El segundo no se presenta como perfil exacto RFC ni óptimo para cualquier servidor. Medir latencia p95/p99 y coste bajo carga; el atacante puede consumir memoria de un endpoint mediante solicitudes aunque nunca acierte contraseña. Un VPS con 1 GiB disponible para verificaciones y perfil 64 MiB permitiría como máximo teórico 16 simultáneas sin otros buffers; si se reserva 512 MiB para resto de app, límite teórico 8, supervisión real puede ser más restrictiva. Colas, rate limiting, autenticación MFA, backoff y límites de procesos; no reducir coste a cero por rendimiento.

## 5. Registro, validación y migración

Formato PHC habitual: `$argon2id$v=19$m=19456,t=2,p=1$<salt>$<tag>`, parámetros y Base64 conforme al perfil. No reconstruir formato de memoria a mano si el backend ofrece derive_phc_encoded y verify_phc_encoded. En el modelo se mantiene dataclass con salt/digest y lista de perfiles autorizados, para evitar asignaciones hostiles (m enorme, longitudes inválidas). Una API que recibe parámetros del cliente puede causar DoS; no confiar en metadatos no autenticados. En servidor, perfiles se gobiernan desde versión de datos, jamás petición de usuario. Un formato propio no interoperable exige tests de migración; preferir framework.

Migración: verificar con perfil antiguo reconocido al inicio de sesión, si éxito y parámetros inferiores a política, generar nueva sal, derivar nuevo verificador con candidato que ya suministró usuario, actualizar mediante compare-and-swap del verificador anterior para no sobrescribir cambio simultáneo de contraseña. Si falla, no migrar; no rehashear digest anterior como si fuera contraseña. No conocer candidatos de cuentas inactivas; usar cambio obligatorio o ventana de transición según política, seguridad y experiencia. Mantener límite temporal para perfiles débiles; no fallback indiscriminado. Borrar/copias históricas se rige por retención y amenazas. Nunca imprimir registros verificadores como prueba; evidencia de éxito/fallo, perfil, latencia agregada y estado de actualización.

**Consolidación:** [10-K](laboratorios/10K-passwords.md). Solo cadena de aula, éxito y fallo, dos sales, actualización de perfil. Compara PBKDF2/scrypt/Argon2id: CPU, memoria, compatibilidad y coste de servicio. Dimensiona concurrencia en tu VM sin saturarla (estimación, no test de carga). R138–R140, R143.
