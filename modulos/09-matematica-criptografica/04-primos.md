# 9.4 — Números primos, primalidad y factorización

[Índice](README.md) · [Anterior](03-euclides-crt.md) · [Siguiente](05-grupos-y-campos.md)

**Objetivos:** distinguir reconocer un primo de factorizar un compuesto; evaluar división de prueba, Fermat y Miller–Rabin, e interpretar resultados acotados.

Un primo es entero >1 cuyos divisores positivos son 1 y él mismo. 1 no es primo, 2 es el único primo par. Un entero >1 es primo o compuesto; su factorización en primos es única salvo orden. Una dificultad de factoring no implica que toda operación con primos sea difícil: comprobar primalidad y multiplicar son operaciones diferentes. La aritmética de este módulo utiliza enteros pequeños, no generación o recuperación de claves reales.

## División de prueba

Si n=ab compuesto con a,b>1, al menos un factor ≤√n. Por tanto basta buscar divisores hasta isqrt(n), excluyendo pares tras comprobar 2. Para 97, √97≈9,85, comprobar 2,3,5,7,9 (se puede optimizar probando solo primos). Ninguno divide. 49 encuentra 7. En Python math.isqrt calcula raíz entera exacta, a diferencia de convertir un entero grande a float. Costo aproximado O(√n) divisiones en peor caso; si n tiene k bits, √n≈2^(k/2), exponencial en tamaño binario. Por eso no se utiliza división simple como generador de primos criptográficos.

## Fermat y pseudoprimos

Teorema pequeño de Fermat: si p primo y gcd(a,p)=1, $a^{p-1}\equiv1\pmod p$. Si falla para candidato n y base a válida, n es compuesto. Si pasa, no prueba primalidad. Por ejemplo 341=11·31 pasa Fermat base2: 2^340 mod341=1. El número 561=3·11·17 es de Carmichael: pasa Fermat para todas las bases coprimas aunque sea compuesto. Cumplir una propiedad necesaria no implica suficiente. No confundir este ejemplo de primalidad con seguridad de un protocolo.

## Miller–Rabin

En un campo primo, $x^2=1$ implica x≡±1; no hay divisores de cero. Para n impar >3, escribimos n−1=2^s d, d impar. Evaluamos x=a^d mod n. Si n primo y 2≤a≤n−2, Fermat exige que la cadena de cuadrados alcance 1 al elevar n−1. Si x inicial es ±1, pasa la base; de lo contrario, antes de alcanzar 1 tiene que aparecer −1 en alguno de los s−1 cuadrados sucesivos. Si no aparece, base testigo de compuesto. Un pseudoprimo fuerte pasa alguna base sin ser primo.

Ejemplo n=21, a=2: n−1=20=4·5, s=2,d=5. x=2^5 mod21=11. Siguiente cuadrado 11² mod21=16; no apareció −1=20. Compuesto. Ejemplo n=17, a=3: n−1=16, s=4,d=1; x=3, cuadrados 9,13,16 (−1), pasa. Para 2047=23·89, n−1=2·1023, pow(2,1023,2047)=1: pasa base2; conjunto de bases detecta compuesto.

| Tipo de resultado | Interpretación |
|---|---|
| falla una base | prueba compuesto bajo algoritmo correcto |
| pasa una base | probable primo respecto a prueba, no prueba universal |
| pasa varias bases aleatorias uniformes independientes | probabilidad de falso positivo ≤4^(−r) para compuesto impar con condiciones de teorema |
| pasa bases predeterminadas en intervalo demostrado | clasificación determinista en ese intervalo, no extrapolable |

La cota probabilística de Miller–Rabin se refiere a azar de elección de bases para **un compuesto fijo**; no dice sin condiciones que probabilidad posterior de que un número sea compuesto sea 4^-r. Esa probabilidad requiere distribución de candidatos y selección. Los primos de protocolos deben generarse y validarse por algoritmos normalizados, incluida fuente de aleatoriedad, propiedades del tamaño y otras restricciones. FIPS 186-5 contiene procedimientos y requisitos de generación/validación pertinentes; no se reproduce una implementación de ellos.

## Código y verificación

[primos.py](codigo/primos.py) usa división y Miller–Rabin con rango n<2^32. Tras dividir por primos pequeños, usa bases 2,3,5,7,11,13,17: el resultado publicado por Jaeschke (1993) sobre pseudoprimos fuertes respalda que este conjunto basta en el intervalo mucho menor elegido. No ampliar límite sin nueva justificación. El test cruza ambos algoritmos sobre 0..9999, muestra n=4294967291 primo y n=2^32−1 compuesto. Esa comprobación exhaustiva parcial demuestra consistencia allí, no recorre los 2^32 casos. La implementación no pretende tiempo constante y **no genera primos ni claves**.

**Consolidación:** calcula n−1 para 97, expresa 2^s d y evalúa base2; explica por qué una prueba con base2 no demuestra primalidad general. **Práctica:** [09-D](laboratorios/09D-primos.md). **Fuentes:** R112, R114, R115.
