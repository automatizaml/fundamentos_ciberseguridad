# 9.5 — Grupos, anillos, campos finitos y GF(2^8)

[Índice](README.md) · [Anterior](04-primos.md) · [Siguiente](06-combinatoria-probabilidad.md)

**Objetivos:** identificar estructura algebraica, calcular órdenes y subgrupos, operar polinomios binarios y diferenciar mod 256 de GF(256).

## Estructuras

Un grupo es conjunto con operación cerrada, asociativa, identidad y un inverso por elemento. No exige conmutatividad; si se cumple se llama abeliano. Z_m con suma modular es grupo de m elementos: identidad 0, inverso de a es −a mod m. Con multiplicación modular, todos los residuos no forman grupo: 0 no tiene inverso, y los compuestos pueden tener otros no invertibles. El subconjunto de unidades $\mathbb Z_m^*=\{a:0\le a<m,\gcd(a,m)=1\}$ sí forma grupo multiplicativo.

Un anillo contempla suma y multiplicación con distributividad y estructura aditiva; puede tener divisores de cero. Un campo es anillo conmutativo con identidad, distinto del anillo trivial, donde todo no-cero tiene inverso multiplicativo. Z_p para p primo es campo. Z_8 no: 2·4=0 mod8. La existencia de campos finitos de tamaño p^k no implica que Z_(p^k) sea campo para k>1. Se construyen mediante extensiones, como cocientes por polinomios irreducibles. Los campos de característica 2 son útiles en aritmética sobre bits.

| Estructura | Identidad aditiva | Identidad mult. | No-cero invertible |
|---|---:|---:|---|
| Z_17 | 0 | 1 | sí |
| Z_8 | 0 | 1 | no |
| GF(2^8) | 0 | 1 | sí |
| Z_256 | 0 | 1 | no |

## Orden y generadores

Orden de elemento g de grupo finito es el menor entero r>0 con g^r=e (notación multiplicativa). La órbita de potencias 1,g,...,g^(r−1) es subgrupo cíclico. Teorema de Lagrange: tamaño de subgrupo divide tamaño de grupo, así r divide |G|. Un generador de grupo cíclico tiene orden igual a |G|. No todos los grupos son cíclicos. Euler: a^φ(m)≡1 mod m para gcd(a,m)=1; φ(m) número de unidades. Fermat es caso primo φ(p)=p−1. Para distintos primos p,q, φ(pq)=(p−1)(q−1). Se conecta con exponente inverso RSA, no implica que conocer φ de módulo real sea público.

Ejemplo unidades mod 15: 1,2,4,7,8,11,13,14 (8 elementos). 2 tiene órbita 1,2,4,8 y orden4. Mod17 todas las 16 clases no-cero son unidades, 4 genera [1,4,16,13] y vuelve a1, no todo grupo. 3 tiene orden16; generador. Mod8 unidades 1,3,5,7; cada distinto de1 tiene orden2; no generador de todo grupo. En protocolos de logaritmo discreto y ECC importa orden de subgrupo, cofactor y validación de elementos, no solo tamaño de campo. No elegir grupos manualmente para seguridad.

[grupos.py](codigo/grupos.py) enumera unidades, simula potencias y encuentra generadores para m≤251. Es algoritmo de exploración educativa, no selección de parámetros criptográficos. Verifica orden divide |G| en intervalo de prueba.

## Campo GF(2^8)

Cada octeto representa un polinomio de grado <8 con coeficientes en F2. 0x57=01010111 corresponde a $X^6+X^4+X^2+X+1$. Sumar polinomios equivale a XOR (coeficientes mod2). Para multiplicar, se multiplica sin acarreo y reduce módulo polinomio irreducible $f(X)=X^8+X^4+X^3+X+1$, representado 0x11b (nueve bits). Es el polinomio de campo usado en AES conforme FIPS 197. No es AES completo; S-box y MixColumns requieren operaciones y definiciones adicionales.

Multiplicar por X equivale a desplazar; si el coeficiente de X^7 era 1, el desplazamiento crea X^8, que se reduce con XOR 0x11b. Así $0x80\times 0x02=0x1b$ en campo. En enteros mod256 sería 0. Para multiplicar 0x57·0x83, 0x83 tiene bits 0,1,7. Calcular potencias sucesivas de X sobre 0x57:

| i | 0x57·X^i (hex) | Usado por 0x83 |
|---:|---|---|
| 0 | 57 | sí |
| 1 | AE | sí |
| 2 | 47 | no |
| 3 | 8E | no |
| 4 | 07 | no |
| 5 | 0E | no |
| 6 | 1C | no |
| 7 | 38 | sí |

XOR 57⊕AE⊕38=C1. Todo elemento no-cero pertenece al grupo de orden255, por tanto x^255=1; inverso x^254. Inverso de 0x53 es 0xca. No invertir 0. [gf256.py](codigo/gf256.py) implementa suma, multiplicación de ocho pasos, potencia e inverso; tests de vectores, distributividad y todos los 255 inversos. El código no implementa S-box, cifrado, modos ni protección de tiempo, nunca sustituye una biblioteca AES.

**Consolidación:** compara 0x80·2 en enteros mod256 y campo; muestra que GF(256) tiene 256 elementos pero no es Z_256. **Práctica:** [09-E](laboratorios/09E-algebra.md). **Fuentes:** R112, R116, R117.
