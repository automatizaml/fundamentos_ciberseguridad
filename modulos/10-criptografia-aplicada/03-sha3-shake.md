# 10.3 — SHA-3, Keccak, XOF y selección de hash

[Índice](README.md) · [Anterior](02-sha256.md) · [Siguiente](04-integridad.md)

**Objetivos:** explicar la esponja y sus parámetros, comparar SHA-2 y SHA-3, reconocer separación de dominios y tamaño de salida; reproducir hashes vía biblioteca.

## 1. Otra manera de procesar un mensaje

SHA-3 no es SHA-256 con otras constantes. SHA-3-256 y SHA-256 producen 256 bits, pero usan construcciones distintas. En Keccak-f[1600] el estado contiene 1600 bits, organizados en 25 carriles de 64 bits como A[x,y,z], x,y∈0…4, z∈0…63. Para las instancias SHA-3 el estado se divide en tasa r y capacidad c, r+c=1600. La tasa es la porción por la que se absorben bloques y se extraen salidas. La capacidad es la parte que queda interna. Inicialmente el estado es cero, no clave secreta.

```text
entrada acolchada -> bloques de r bits
 bloque 1 XOR en tasa -> permutación F
 bloque 2 XOR en tasa -> permutación F -> ... -> estado
 salida: extraer tasa -> F -> extraer tasa -> ... -> truncar a longitud
           capacidad permanece interna
```

La separación de dominios y el padding hacen inequívoca la variante. El terminador de dominio y el multi-rate padding no se equivalen al 0x80 seguido de longitud de SHA-256. En representación de bytes alineados, la delimitación usual de SHA-3 comienza con 0x06 en el byte correspondiente y se combina con el bit de terminación 0x80; SHAKE usa delimitador 0x1f. Para un límite de bloque se deben combinar bits correctamente. Una implementación genérica debe seguir la notación de bits y carriles de FIPS 202. No confundir Keccak-256 usado en algunos sistemas con SHA3-256: mismo tamaño, distinta delimitación → digests distintos.

| Variante | r (bits) | c (bits) | Salida |
|---|---:|---:|---|
| SHA3-224 | 1152 | 448 | 224 bits |
| SHA3-256 | 1088 | 512 | 256 bits |
| SHA3-384 | 832 | 768 | 384 bits |
| SHA3-512 | 576 | 1024 | 512 bits |
| SHAKE128 | 1344 | 256 | longitud solicitada |
| SHAKE256 | 1088 | 512 | longitud solicitada |

SHA3-256 absorbe 136 bytes por bloque de tasa, no 64 bytes. En una XOF se extraen tantos bytes como solicite el llamador; si se piden más de una tasa se vuelve a permutar. La cota de seguridad de la esponja es función de capacidad, tamaño de salida y modelo de permutación; al pedir 1000 bytes de SHAKE128 no se obtiene una clave con 8000 bits de seguridad. La longitud de salida de una XOF debe formar parte del perfil, no elegirse desde un campo externo arbitrario.

## 2. Las cinco transformaciones de una ronda

Keccak-f[1600] tiene 24 rondas. Cada transformación actúa de modo diferente: difusión entre columnas (θ), rotaciones por carril (ρ), permutación de posiciones (π), no linealidad por filas (χ) y constante de ronda (ι). Es útil interpretar el estado en carriles de 64 bits, mod 5 para índices x,y:

- θ calcula C[x]=XOR de los cinco carriles de columna x. D[x]=C[x−1] XOR ROT(C[x+1],1). Se agrega D[x] por XOR a cada carril A[x,y]. Una dependencia cruza columnas.
- ρ rota cada carril por un desplazamiento fijado por la norma; π redistribuye carriles a otras coordenadas. Para cada A[x,y], B[y,(2x+3y) mod 5]=ROT(A[x,y],r[x,y]).
- χ actualiza A[x,y]=B[x,y] XOR ((NOT B[x+1,y]) AND B[x+2,y]); debe utilizar todos los B anteriores y ancho de 64 bits.
- ι hace XOR de la constante de ronda en A[0,0], rompiendo simetrías.

Estas son permutaciones de estado, no comprimen directamente 1600 a 256. Absorber y exprimir hace posible la salida de longitud variable. El hash no revela todo el estado interno, a diferencia del estado de encadenamiento SHA-256 completo; la extensión clásica de longitud no se traslada automáticamente. Tampoco se recomienda diseñar un MAC casero a partir de SHA-3: KMAC en SP 800-185 o HMAC según interoperabilidad.

## 3. Selección práctica y vectores

```python
import hashlib
m = b"abc"
print(hashlib.sha256(m).hexdigest())
print(hashlib.sha3_256(m).hexdigest())
print(hashlib.shake_128(m).hexdigest(16))
assert hashlib.shake_128(m).digest(16) == hashlib.shake_128(m).digest(32)[:16]
```

Los resultados SHA3-256 son `3a985da74fe225b2045c172d6bd390bd855f086e3e9d525b46bfe24511431532`; SHAKE128 de 16 bytes: `5881092dd818bf5cf8a3ddb793fbcba7`. SHAKE devuelve el prefijo de la misma secuencia cuando se amplía la longitud solicitada. No usar salidas de longitudes o contextos distintos como si fueran claves independientes sin separación de dominios.

Elegir perfil en contrato: hash de documentos interoperable con consumidores que esperan SHA-256, SHA3-256 cuando la especificación lo requiera, SHA-512 para ciertos estándares/entornos, SHAKE para XOF definida en un esquema. No adoptar una función solo por velocidad benchmark: plataforma y soporte influyen. SHA-1 y MD5 se conservan en ciertos comprobantes heredados no adversariales, no como garantía nueva de seguridad.

Una colisión ideal en un hash de b bits se asocia a escala 2^(b/2) de consultas; preimagen ideal 2^b. Para un identificador truncado de 16 bytes, colisión ideal se sitúa en escala 2^64, aunque el hash original sea SHA-256. Si se guarda un hash completo de 32 bytes BINARY, no confundir con cadena hex de 64 bytes ASCII. Base64 convencional para 32 bytes ocupa 44 caracteres con padding; si se usa Base64URL especificar si padding se conserva.

**Consolidación:** ejecuta el bloque y reproduce los tres valores. Calcula tasa de SHA3-384 en bytes (104) y compara con SHA-256 (64). ¿Por qué no usar SHAKE como verificador de contraseñas rápido? En [laboratorio 10-O](laboratorios/10O-representacion.md) y [anexo A](anexos/A-hashes.md) hay consultas reproducibles.
 
**Fuentes:** R130–R131, R146 (SP 800-185).
