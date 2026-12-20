# Glosario del módulo 09

[Índice](README.md)

| Término | Significado y distinción |
|---|---|
| Bit / byte | Unidad binaria / grupo usual de ocho bits. Tamaño de representación no es fuerza. |
| Endianness | Orden de bytes de un valor multibyte; no cambia por sí solo el entero. |
| XOR | Suma bit a bit en F2; reversible al repetir operando. |
| Congruencia | Igualdad de clases de residuos para un módulo. |
| Residuo canónico | Representante 0…m−1 para módulo positivo m. |
| MCD | Máximo común divisor de enteros. |
| Identidad de Bézout | Combinación lineal entera de dos números igual a su MCD. |
| Inverso modular | Elemento b tal que ab≡1; existe si MCD(a,m)=1. |
| CRT | Teorema chino del resto; el modelo usa módulos coprimos. |
| Primo | Entero >1 con exactamente dos divisores positivos. |
| Pseudoprimo | Compuesto que satisface un criterio de primalidad específico. |
| Miller–Rabin | Prueba de primalidad fuerte; garantías dependen de bases y dominio. |
| Factorización | Descomponer un entero en factores; diferente de decidir primalidad. |
| Grupo | Conjunto con operación asociativa, identidad e inverso, cerrado. |
| Orden de un elemento | Menor exponente positivo que devuelve identidad (notación multiplicativa). |
| Generador | Elemento que por operaciones repetidas produce todo el grupo cíclico. |
| Subgrupo | Subconjunto que también es grupo con la operación heredada. |
| Anillo | Estructura con suma y producto compatibles; no todos los no nulos tienen inverso. |
| Campo | Anillo con división por cualquier elemento no nulo; conmutativo. |
| GF(256) | Campo con 256 elementos; distinto de Z/256Z. |
| Polinomio irreducible | No descomponible en factores no constantes en el campo considerado. |
| Independencia | Distribución conjunta factoriza en las marginales pertinentes. |
| Probabilidad condicional | Probabilidad de A dado B cuando P(B)>0. |
| Bayes | Expresa la condicional inversa en términos de verosimilitud y prior. |
| Shannon | Medida media de incertidumbre de una distribución. |
| Min-entropía | −log₂ de la mayor probabilidad; destaca el resultado más probable. |
| Entropía empírica | Medida estimada con frecuencias; no certificación. |
| PRNG | Generador pseudoaleatorio determinista. |
| CSPRNG | Generador diseñado para seguridad criptográfica bajo sus supuestos. |
| DRBG | Generador determinista de bits aleatorios sujeto a requisitos de diseño, inicialización y estado. |
| Sesgo modular | Probabilidades desiguales producidas al reducir un espacio uniforme incompatible con el rango. |
| Nonce | Valor cuyo requisito depende del esquema, frecuentemente no repetición por clave. |
| Salt | Valor auxiliar que diversifica derivaciones; normalmente público. |
| Preimagen | Entrada correspondiente a salida dada de una función. |
| Segunda preimagen | Otra entrada con la salida de una entrada dada. |
| Colisión | Dos entradas distintas con igual salida. |
| Problema de cumpleaños | Probabilidad de alguna coincidencia entre muestras de un espacio. |
| Fuerza criptográfica | Estimación del trabajo requerido para romper una propiedad, no longitud por sí sola. |
| RSA | Familia de esquemas basados en aritmética modular; la identidad de aula no es un esquema. |
| Diffie–Hellman | Acuerdo de secreto bajo hipótesis de grupo; no autentica por sí solo. |
| Curva elíptica | Curva algebraica no singular con ley de grupo en puntos. |
| Punto al infinito | Identidad de grupo de puntos; representación especial. |
| Multiplicación escalar | Repetir suma de un punto; no multiplicar coordenadas. |
| Logaritmo discreto | Dado generador y elemento, recuperar exponente; versión aditiva equivalente en grupo cíclico. |
| Retículo | Conjunto de combinaciones lineales enteras de una base independiente. |
| LWE / Module-LWE | Familias de problemas de aprendizaje con errores; variantes tienen estructuras diferentes. |
| KEM | Mecanismo de encapsulación de claves; no cifra directamente archivos. |
| ML-KEM | KEM normalizada en FIPS 203; el modelo polinómico del curso no la implementa. |
| Canal lateral | Información filtrada por comportamiento físico o de implementación, como tiempo. |
| Tiempo constante | Disciplina cuyo propósito es evitar dependencia observable de secretos; no garantizada por estos programas. |
