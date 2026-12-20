# 9.12 — Vectores, polinomios, retículos y el puente a ML-KEM

[Índice](README.md) · [Anterior](11-curvas-elipticas.md)

**Objetivos:** calcular operaciones vectoriales y polinómicas modulares, explicar problemas de aprendizaje con errores y separar intuición didáctica de una KEM normalizada y de afirmaciones de seguridad cuántica.

## Problemas diferentes

RSA y DH/ECC clásicos se apoyan en dificultades asociadas a factorización o logaritmos discretos (y otras hipótesis según esquema). Shor demuestra que en un computador cuántico con recursos adecuados esos problemas tienen algoritmos eficientes en tamaño de entrada dentro de su modelo; no significa que cualquier equipo cuántico disponible rompa hoy claves de producción. La criptografía postcuántica busca familias de problemas para los que no se conocen ataques cuánticos eficientes pertinentes con parámetros seguros. Es resistencia basada en conocimiento actual y análisis, no una prueba absoluta de invulnerabilidad.

NIST FIPS 203 publicado en agosto de 2024 especifica ML-KEM, mecanismo de encapsulación de claves basado en retículos de módulos, con conjuntos ML-KEM-512, -768, -1024. Una KEM establece secreto compartido mediante encapsulación/decapsulación según interfaz, no es firma ni cifrado arbitrario de documentos. Su seguridad se relaciona con dificultad de Module Learning With Errors (MLWE). El propio NIST mantiene notas de erratas potenciales y futuras actualizaciones; consultar texto y errata vigentes antes de implementación. Módulo 12 estudiará migración, ML-DSA/SLH-DSA y uso de bibliotecas.

## Retículos e intuición lineal

Un retículo euclidiano se obtiene a partir de una base linealmente independiente de vectores mediante combinaciones con coeficientes enteros. En 2D, con b1=(2,1), b2=(1,3), expresiones i b1+j b2 producen puntos discretos (p.ej. 2b1+b2=(5,5)), no todo punto real. Existen bases diferentes del mismo conjunto; la geometría, dimensión y longitudes influyen en problemas como encontrar vectores cortos o cercanos. Esto no equivale a decir que toda aritmética modular o todo retículo es seguro. La dimensión, distribución de ruido y parámetros determinan dificultades concretas.

En LWE clásico, se consideran ecuaciones de forma $b_i=\langle a_i,s\rangle+e_i\pmod q$ con a_i y b_i visibles en el modelo, s vector y e_i errores pequeños de distribución definida. Sin error, en un campo y con suficientes ecuaciones independientes, álgebra lineal resuelve un sistema de rango completo. Con error desconocido, se busca distinguir distribuciones o inferir información bajo un problema específico; el ruido cambia la estructura exacta y los problemas se relacionan con dificultades de retículos en ciertas reducciones y parámetros. No basta «añadir ruido» para obtener cifrado seguro; hace falta diseño de mecanismo, distribuciones, tamaños, corrección, seguridad activa y validación.

Ejemplo de cálculo, no búsqueda: q=17, a=(4,7), s=(2,3) públicos en ejercicio. Producto escalar 4·2+7·3=29≡12 mod17. Error e=−1 da b=11. Distinguir residuo canónico de −1 (16) de representación centrada (−1). La ecuación limpia no se cumple exactamente al añadir error, pero todas las variables son conocidas y la dimensión es diminuta. No constituye ejemplo de ataque ni de generación de claves.

## Anillos de polinomios

Representar a(X)=a0+a1X+... por vector de coeficientes. En $R=\mathbb Z_{17}[X]/(X^4+1)$ los coeficientes se reducen mod17 y relación X⁴≡−1. Multiplicar dos polinomios usa convolución negacíclica: términos con grado i+j≥4 vuelven a grado i+j−4 con signo opuesto. No es la misma operación que GF(2^8) estudiada; acá coeficientes en F_17, cociente por X^4+1 que incluso es reducible en F_17, así no se debe llamar campo. Por ejemplo (X²−4)(X²+4)=X⁴−16≡X⁴+1 mod17; factores no cero cuyo producto en cociente es cero. Un anillo puede ser útil en criptografía aunque no sea campo.

| Producto | Resultado en el anillo del ejercicio |
|---|---|
| X³·X | −1≡16 |
| (1+2X)(3+X) | 3+7X+2X² |
| (X²−4)(X²+4) | 0 |

Para comprender ruido polinómico, usa a=(1,2,3,4), s=(2,0,1,0), e=(1,0,−1,0). a·s=(16,0,7,10) mod17; sumar e produce (0,0,6,10); diferencia modular (1,0,16,0). Se conocen los operandos, no se genera clave ni KEM. [polinomios.py](codigo/polinomios.py) realiza suma y convolución negacíclica en grado4; valida longitud y coeficientes, pruebas de identidad, distributividad, cero y wrap.

ML-KEM usa un anillo polinómico completamente distinto en parámetros: q=3329, n=256 y cociente X^256+1, vectores/matrices de polinomios de rangos especificados; usa representaciones, NTT para acelerar cálculos, compresión/descompresión, distribuciones de ruido y algoritmo normalizado de key generation/encapsulation/decapsulation. Nuestro código **no implementa** estas operaciones del estándar, no genera claves, no modela NTT, ni estima fuerza. El tamaño de los conjuntos 512/768/1024 es designación, no «bits exactos de seguridad». NIST establece categorías de seguridad con criterios específicos; no equiparar números del nombre con simétrico. No diseñar un algoritmo propio variando q, n y ruido.

## Consecuencia profesional

En un SaaS como SAD, es necesario inventariar algoritmos de TLS, bibliotecas y claves, distinguir protección de datos y firmas, vida útil/confidencialidad futura, disponibilidad del proveedor y compatibilidad. El ejercicio final no modifica infraestructura: clasifica dependencias y estima si se requiere plan de agilidad. Que una familia se considere postcuántica no garantiza ausencia de fallos de implementación, autenticación de identidad ni seguridad de la app. Seguir especificaciones, bibliotecas y actualizaciones.

**Consolidación:** calcula X^7·X en cociente usando reducción por X⁴+1; explica por qué un error pequeño cambia ecuación lineal exacta y por qué el pequeño anillo didáctico no es ML-KEM. **Práctica:** [09-L](laboratorios/09L-polinomios.md). **Fuentes:** R125, R128, R129.
