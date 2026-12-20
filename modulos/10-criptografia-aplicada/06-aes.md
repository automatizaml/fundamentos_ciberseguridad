# 10.6 — AES: campo finito, transformaciones, rondas y expansión de clave

[Índice](README.md) · [Anterior](05-hmac.md) · [Siguiente](07-modos-bloques.md)

**Objetivos:** derivar las transformaciones principales de AES, seguir el vector intermedio ronda a ronda, distinguir tamaño de bloque y clave y explicar la importancia de la implementación. Lectura FIPS 197 (actualización editorial 2023, R117).

## 1. El bloque es fijo; el tamaño de clave cambia

AES es una permutación con clave sobre bloques de 128 bits. Para cada clave K, E_K toma 16 bytes y da 16 bytes, D_K invierte la permutación. No introduce longitud, IV, padding ni autenticación: son tareas del modo o esquema que lo utiliza. La variante AES-128 usa clave de 16 bytes, diez rondas; AES-192, 24 bytes y doce; AES-256, 32 bytes y catorce. En las tres, bloque de 16 bytes. Si ciframos 1 MiB, 65536 bloques de AES; aumentar clave de 128 a 256 no cambia el tamaño de bloque ni elimina requisitos de nonce del esquema.

El estado S es una matriz 4×4 de bytes, indexada por columna: s[r,c]=input[r+4c]. Para el vector público 00112233445566778899aabbccddeeff:

| | c0 | c1 | c2 | c3 |
|---|---|---|---|---|
| r0 | 00 | 44 | 88 | cc |
| r1 | 11 | 55 | 99 | dd |
| r2 | 22 | 66 | aa | ee |
| r3 | 33 | 77 | bb | ff |

K=000102030405060708090a0b0c0d0e0f. AddRoundKey aplica XOR entre estado y 16 bytes de clave de ronda, por lo que S0 serializado queda 00102030405060708090a0b0c0d0e0f0. Es operación invertible al repetir XOR. La confusión de orientación fila/columna es un error común de tablas y pruebas.

## 2. SubBytes: una sustitución no lineal construida algebraicamente

El campo GF(2^8) representa un byte como polinomio en x con coeficientes 0,1. El polinomio irreducible de AES es m(x)=x^8+x^4+x^3+x+1 (0x11b). Suma es XOR, no suma entera con acarreo. La multiplicación por x, xtime, desplaza a izquierda y, si bit alto era 1, reduce XOR por 0x1b después de recortar a ocho bits. Ejemplo: xtime(0x80)=0x1b. Producto 0x57·0x83=0xc1 en este campo, no producto mod 256 (0x85). Todos los bytes no nulos tienen inverso por multiplicación, a^254, porque el grupo multiplicativo contiene 255 elementos.

Para construir S-box, primero x→x^-1 en GF(2^8) (0 se lleva a 0). Luego aplicar transformación afín sobre 8 bits, y XOR constante 0x63. En notación de rotación circular de byte: S(x)=y XOR ROTL1(y) XOR ROTL2(y) XOR ROTL3(y) XOR ROTL4(y) XOR 0x63. Por ejemplo 0x00→0x63; 0x53 tiene inverso 0xca, el resultado afín es 0xed. El inverso rompe linealidad; composición afín mantiene invertibilidad y otras propiedades. No es tabla de reemplazo arbitraria; la norma fija su construcción exacta. Nuestro `aes_ronda.py` calcula inversos por 254 multiplicaciones para mostrar el campo; es deliberadamente lento y no adecuado para claves reales ni resistente a temporización.

Al aplicar SubBytes sobre S0, obtenemos 63cab7040953d051cd60e0e7ba70e18c. Sustituir cada byte por separado aún no mezcla posiciones. Se necesita difusión entre columnas.

## 3. ShiftRows y MixColumns: difundir dependencias

ShiftRows conserva la fila 0, rota fila 1 una columna a izquierda, fila 2 dos, fila 3 tres. Después, 6353e08c0960e104cd70b751bacad0e7. Ahora cada columna contiene bytes procedentes de distintas columnas antes de rotar.

MixColumns multiplica cada columna (a0,a1,a2,a3) por matriz fija sobre GF(256):

$$
\begin{bmatrix}02&03&01&01\\01&02&03&01\\01&01&02&03\\03&01&01&02\end{bmatrix}
\begin{bmatrix}a_0\\a_1\\a_2\\a_3\end{bmatrix}
$$

Ejemplo primera columna después de ShiftRows: (63,53,e0,8c). Primera salida: (02·63) XOR (03·53) XOR e0 XOR 8c = c6 XOR f5 XOR e0 XOR 8c = 5f. Segunda fila: 63 XOR (02·53) XOR (03·e0) XOR 8c. En campo xtime(e0)=db; 03·e0=db XOR e0=3b, por tanto 63 XOR a6 XOR 3b XOR 8c=72. Tercero 64, cuarto 15. Resultado completo 5f72641557f5bc92f7be3b291db9f91a. El cálculo no es multiplicar enteros y recortar. El inverso de la matriz emplea coeficientes 0e,0b,0d,09 en estructura circulante; gracias a invertibilidad descifrado recupera la entrada para cada clave.

## 4. Expansión de clave

La clave original se divide en palabras de 32 bits. AES-128 Nk=4, AES-192 Nk=6, AES-256 Nk=8. Se generan 4·(Nr+1) palabras (44,52,60). Para i≥Nk, temp=w[i−1]. Si i mod Nk=0: aplicar RotWord (rotación de cuatro bytes), SubWord (S-box por byte), XOR Rcon[i/Nk] con byte de potencia de 02 en campo y ceros restantes. Si Nk=8 y i mod Nk=4, se aplica SubWord adicional. Finalmente w[i]=w[i−Nk] XOR temp. Cuatro palabras consecutivas forman la clave de ronda. No hay un azar nuevo ni clave independiente por ronda: provienen del schedule.

Con clave del vector, w3=0c0d0e0f, RotWord=0d0e0f0c; SubWord=d7ab76fe; añadir Rcon1=01000000: d6ab76fe. w4=w0 XOR resultado=d6aa74fd. w5=w1 XOR w4=d2af72fa. w6=w2 XOR w5=daa678f1. w7=w3 XOR w6=d6ab76fe. Clave ronda 1: d6aa74fdd2af72fadaa678f1d6ab76fe. AddRoundKey con salida MixColumns produce 89d810e8855ace682d1843d8cb128fe4.

```text
AddRoundKey inicial
  rondas 1..Nr-1: SubBytes -> ShiftRows -> MixColumns -> AddRoundKey
  ronda Nr:       SubBytes -> ShiftRows -> AddRoundKey
```

La última ronda omite MixColumns. El descifrador usa transformaciones inversas en orden normativo y claves de ronda correspondientes. Invertibilidad no prueba seguridad; seguridad computacional se analiza con criptoanálisis y margen de rondas. Traza solo ronda 1 con valores públicos, sin producir un cifrador de uso general. Para el vector completo AES-128, ciphertext final según FIPS 197: 69c4e0d86a7b0430d8cdb78070b4c55a; el anexo verifica con backend real únicamente en ECB de un bloque público.

## 5. Implementación física

Tablas S-box consultadas por índice dependiente de datos pueden originar patrones de caché; usar una implementación mantenida que aproveche AES-NI u otras instrucciones apropiadas cuando disponibles. ARMv8 puede disponer de extensiones criptográficas; medir en hardware real. No confundir disponibilidad de instrucciones con certificación de módulo o uso probado por backend. No inventar contramedidas a canales laterales en código de alto nivel. Distinguir fuerza de clave de límite de datos de modo, que depende del bloque, nonces y autenticador.

**Consolidación:** [10-D](laboratorios/10D-aes.md). Calcula la primera columna y w4 a mano, ejecuta la traza; localiza dónde vive la no linealidad, dónde la difusión y qué paso introduce clave. Explica por qué el programa no cifra documentos. 
