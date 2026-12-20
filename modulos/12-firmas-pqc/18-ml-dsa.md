# 18. ML-DSA: firma basada en módulos de retículos

**Objetivo:** comprender estructura y propósito de firma ML-DSA, sus parámetros, firma/verificación y diferencia respecto a KEM. FIPS 204 final y erratas (R188).

## 1. Problemas y parámetros

ML-DSA deriva de Dilithium, no necesariamente interoperable con versiones anteriores del concurso. Trabaja con polinomios modulo X^256+1 sobre q=8380417, distinto de ML-KEM. Usa dimensiones (k,ℓ) y límites de norma, distribuciones, redondeo, hints, hashes y expansiones definidos. No usar código de ring toy para construir firma. Dificultad relacionada con Module-LWE y Module-SIS (y variantes en análisis): aproximadamente, hallar vector pequeño que satisface ciertas relaciones mod q o distinguir información ruidosa, no resolver simple RSA. Las garantías dependen de parámetros, modelo de hash, sampling/rechazo y supuestos de seguridad. 

Matriz pública A generada de seed ρ; secretos pequeños s1,s2; t=A*s1+s2. Power2Round descompone t=t1*2^d+t0 en parte alta pública y parte baja privada. Clave pública codifica ρ,t1. Clave privada contiene material para reproducir secretos s1,s2,t0, semillas y hash de pública (según representación normativa). Se preserva semilla/key solo bajo custodia; OpenSSL puede representar privada como semilla o expansión en ASN.1/PEM. Tamaño del archivo no necesariamente tabla cruda. Generar privada PQ requiere CSPRNG y mecanismos resistentes a fugas igual que clásicas.

## 2. Signatura Fiat-Shamir con rechazo (explicación simplificada)

La idea de desafío-respuesta interactivo se transforma en no interactivo mediante hash del mensaje y compromiso (Fiat-Shamir), con detalles de seguridad:
1. Derivar μ vinculado a hash de pública y mensaje (en formato puro, dominio y contexto según especificación). Se deriva aleatoriedad para máscara y, sea modo determinista o hedged aprobado, según estándar.
2. Muestrear vector en rango y, llamado y, computar w=A*y. Extraer bits altos w1=HighBits(w) mediante descomposición especificada.
3. Calcular desafío comprimido c̃=H(μ || encoding(w1)), expandir a polinomio challenge c de características (coeficientes pequeños y número fijo de no-cero).
4. z=y+c*s1. Comprobar normas de z y low bits de w−c*s2, y otras restricciones de t0/hints. Rechazar internamente candidatos que no satisfacen límites para evitar fuga de secretos y cumplir distribución. No divulgar número de iteraciones si implementación puede tener problema de canal lateral. El hint h representa ajuste para reconstrucción de parte alta sin publicar secretos; se controla su peso. La firma codifica (c̃,z,h).
5. Verificador obtiene c de c̃, deriva μ de pública y mensaje/ctx, computa expresión A*z−c*t1*2^d, utiliza h y UseHint para reconstruir w1' y compara hash de μ y w1' con c̃, comprueba límites/encoding.

Motivación algebraica: A*z=A*y+c*A*s1. Con t=A*s1+s2, A*z−c*t=A*y−c*s2. Como t1*2^d=t−t0, se obtiene w+c*t0−c*s2; el hint ayuda a reconstruir parte alta del compromiso dentro de condiciones. Esta ecuación explica estructura sin ser implementación ni prueba de seguridad. Un algoritmo ingenuo sin rechazo apropiado puede filtrar información de secretos. El estándar define sampling, NTT, codificaciones y checks, biblioteca los ejecuta. Verificación inválida no debe dar pie a recalcular «hasta que resulte». 

## 3. Tamaños normativos y medición local

| Parámetro | Categoría | k,ℓ | Pública (bytes) | Privada expandida (bytes) | Firma (bytes) |
|---|---:|---|---:|---:|---:|
| ML-DSA-44 | 2 | 4,4 | 1312 | 2560 | 2420 |
| ML-DSA-65 | 3 | 6,5 | 1952 | 4032 | 3309 |
| ML-DSA-87 | 5 | 8,7 | 2592 | 4896 | 4627 |

FIPS 204 tablas 1 y 2. No multiplicar dimensión 4,4 y deducir bytes de clave; encoding es específico. Firmas de ML-DSA son de longitud fija para conjunto. Hash firma PSS y Ed25519 de tamaños 256/64 bytes comparativos, ML-DSA-65 3309/64≈51,7 veces firma Ed25519 desnuda, no tamaño completo de PDF. PDF hex reserva dos caracteres por byte más delimitadores, CMS incluye DER y certificados, timestamp y evidencia pueden superar tamaño de firma. Para ML-DSA-87 4627 bytes, hex 9254 caracteres solo firma. Un PDF con placeholder CMS de 8192 bytes diseñado para ECDSA puede quedar pequeño si cadena, atributos y firmas PQ crecen; no truncar, ajustar perfil y probar generación. El tamaño de pública y certificados crece, impacto en validación/cachés, directorios, mensajería y carga. Medir rendimiento antes de seleccionar; las pruebas no son benchmark.

## 4. Pure y prehash, contexto y compatibilidad

FIPS 204 distingue variantes de ML-DSA firma directa y HashML-DSA prehash con framing/dominio/contexto definidos; no usar ML-DSA sobre SHA256(m) y afirmar que es HashML-DSA. El soporte de contexto y modos de OpenSSL depende de API/versiones. El wrapper pq_firma.py usa -rawin y sign/verify con archivo sintético y conjunto fijo, sin -digest implícito; se verifica el mismo dato. No exporta privada fuera del temporal ni imprime firmas. Genera segundas claves para probar que firmar correctamente no basta cuando verificador espera otra pública. Los seis perfiles de prueba incluyen 3 ML-DSA y 3 SLH-DSA. Los nombres disponibles del proveedor OpenSSL no demuestran interoperabilidad con CMS/PDF/PKI ni cumplimiento de módulo FIPS. La adopción requiere certificados y algoritmos de firma soportados por ambos extremos, política y pruebas de formatos.

## 5. Migración dual

Para transición puede requerirse firma clásica y PQ sobre el mismo contexto, con política AND explícita y claves vinculadas a mismo principal. Si basta cualquiera (OR), un adversario capaz de romper método clásico puede sustituir evidencia aun donde se esperaba protección PQ. Formato, identidad de par de claves, conjunto permitido y algoritmo deben estar comprometidos en datos y política externa; no confiar en que blob define si falta una firma. No construir estándar híbrido propio de producción. El laboratorio hibrido.py demuestra AND sobre Ed25519 y ML-DSA-44, mismo frame y nombre de suite; prueba faltante, alteración, contexto y clave incorrecta. El nivel real depende de composición y especificación, no se afirma formalmente combinación segura.

**Práctica:** [S](laboratorios/S-pq-firma.md) y [T](laboratorios/T-hibrido.md). Compara tamaños y pruebas negativas. Explica por qué secreto de KEM de 32 no es firma y por qué una firma PQ real no es automáticamente FEA ni PAdES. 
Siguiente: [SLH-DSA](19-slh-dsa.md).
