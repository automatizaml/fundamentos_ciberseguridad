# 9.1 — Bits, enteros, representaciones y modelos criptográficos

[Índice](README.md) · [Siguiente](02-aritmetica-modular.md)

**Objetivos:** distinguir representación, operación matemática, propiedad criptográfica y seguridad de implementación; calcular tamaños, serializar palabras y explicar costos asintóticos.

## Qué significa demostrar seguridad

La criptografía no es solamente convertir un mensaje en texto ilegible. Un sistema puede necesitar confidencialidad, integridad, autenticidad del origen, acuerdo de clave o firmas verificables. No todos esos objetivos se obtienen con la misma operación. Una codificación no cifra; un hash no es un cifrado reversible; una firma no es simplemente un cifrado con clave privada; una clave de cifrado no es una contraseña. En módulos 10–12 estudiaremos construcciones normalizadas con bibliotecas y protocolos. Aquí nos concentraremos en mecanismos matemáticos que hacen inteligibles sus propiedades.

Cuando se afirma que un algoritmo es seguro, preguntar: ¿contra qué adversario y con qué recursos?, ¿en qué modelo de seguridad?, ¿qué problema matemático se supone difícil?, ¿qué operación ofrece garantía?, ¿qué parámetros y efectos de implementación se incluyen? Una prueba bajo una hipótesis no prueba que esa hipótesis nunca pueda ser falsa; una prueba funcional que obtiene el mensaje original tampoco demuestra confidencialidad. En SAD (caso ficticio de portal documental y de personas), una firma válida no resuelve por sí sola autorización, identidad jurídica, fuga de documentos o protección de claves.

## Octetos e interpretación

Una cadena de $n$ bits tiene $2^n$ valores posibles. Un octeto tiene ocho bits; un entero sin signo de $w$ bits se representa entre 0 y $2^w-1$. El bit más significativo de una palabra aporta mayor peso, no necesariamente es el primero transmitido en toda codificación. En hexadecimal, cada dígito codifica cuatro bits; dos dígitos un octeto. Base64 representa grupos de bits con un alfabeto de texto y posible padding, no añade entropía ni confidencialidad.

| Representación | Ejemplo de los mismos 2 octetos |
|---|---|
| Hexadecimal | 12 34 |
| Binario | 00010010 00110100 |
| Big endian | $0x1234=4660$ |
| Little endian | $0x3412=13330$ al interpretar el mismo orden de octetos |

Para representar 4660 como dos octetos little endian hay que emitir 34 12; recuperar el valor exige misma longitud, signedness y endian. 1 como entero no revela si originalmente era 01, 00 01 o una palabra de 32 bits. Sin un contrato de serialización, dos componentes pueden calcular resultados distintos sobre datos que parecen equivalentes.

Una firma de un documento depende de los bytes exactos o una canonicalización definida por su formato/protocolo. El texto «é» puede tener diferentes secuencias Unicode equivalentes visualmente; cambios de línea LF/CRLF y soporte de encoding alteran bytes. No elegir canonicalización improvisada después de firmar, ni suponer que base64 y JSON equivalen a una representación única. Para calcular hashes o firmar, utilizar formatos especificados y comprobar la versión.

## Operaciones binarias

XOR (⊕) vale 1 cuando ambos bits son distintos. Como tabla:

| a | b | a⊕b |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

$a\oplus a=0$ y $(a\oplus b)\oplus b=a$. XOR es suma en $\mathbb F_2$; no es suma de enteros con acarreo. Por ejemplo A5 XOR 3C = 99. Un XOR reversible no es por ello cifrado seguro; una construcción requiere reglas de generación y uso de claves, seguridad del flujo de bits, no reutilización indebida y autenticación cuando corresponda. Aquí no cifra documentos ni recupera datos ajenos.

Rotación de una palabra mueve los bits circularmente, a diferencia del desplazamiento, que pierde o añade bits según contrato. Python representa enteros con precisión arbitraria, no con overflow fijo: para emular palabra se usa máscara $(2^w-1)$. Rotar 10010001 un bit a izquierda con ancho 8 da 00100011. Cambiar ancho cambia cálculo.

## Crecimiento y costo

Bit length es $\lfloor\log_2 n\rfloor+1$ para entero positivo; cero tiene bit_length 0 en Python. Una operación aritmética grande tiene costo dependiente del tamaño en bits; tratar multiplicaciones enormes como una operación de tiempo constante en un modelo asintótico es una simplificación. Distingue complejidad en número de operaciones abstractas de tiempo real, memoria y latencia. Una búsqueda de $2^n$ candidatos para un secreto uniforme ideal es exponencial en n; duplicar n no duplica costo. No todos los problemas criptográficos tienen costo precisamente $2^n$; algoritmos especializados pueden alterar relación.

Ejemplo: 32 bits de espacio son 4.294.967.296 valores; 128 bits son aproximadamente $3,40\cdot10^{38}$. Comparar espacios, no estimar tiempos de compromiso de contraseñas reales. Para entender seguridad se debe conocer distribución, recursos, límites de intentos, coste de verificación y posibles ataques matemáticos relevantes. NIST expresa fuerza criptográfica en bits de trabajo estimado; no es automáticamente longitud de clave.

[bits.py](codigo/bits.py) implementa codificación de enteros no negativos, inversión, XOR de octetos de igual tamaño y rotación de ancho explícito; valida truncamiento, longitud y límites. Todas las entradas son constantes didácticas. No contiene un cifrador.

**Consolidación:** I. Representa 0x00ff en 2 octetos para ambos endianness. II. Explica por qué longitud de un texto hexadecimal no es igual al número de bits de entropía. III. Describe un error de interpretación al serializar un documento para hashing. **Práctica:** [09-A](laboratorios/09A-bits.md). **Fuentes:** R112, R113, R124.
