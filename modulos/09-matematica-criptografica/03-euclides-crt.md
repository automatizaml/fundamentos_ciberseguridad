# 9.3 — Máximo común divisor, inversos y teorema chino del resto

[Índice](README.md) · [Anterior](02-aritmetica-modular.md) · [Siguiente](04-primos.md)

**Objetivos:** ejecutar Euclides y Euclides extendido, justificar inversos, resolver un sistema de congruencias coprimas y comprender límites.

## Euclides

El máximo común divisor (MCD) de a y b es el mayor entero positivo que divide a ambos cuando al menos uno no es cero. Si $a=qb+r$, cualquier divisor común de a,b divide r; y cualquier divisor común de b,r divide a. Por tanto $\gcd(a,b)=\gcd(b,r)$. Los residuos decrecen hasta cero. En Python math.gcd acepta signos y define gcd(0,0)=0; nuestro egcd excluye (0,0) porque se exige MCD positivo para el ejercicio.

Ejecutemos 240 y 46:

| Paso | División | Resto |
|---:|---|---:|
| 1 | 240 = 5·46 + 10 | 10 |
| 2 | 46 = 4·10 + 6 | 6 |
| 3 | 10 = 1·6 + 4 | 4 |
| 4 | 6 = 1·4 + 2 | 2 |
| 5 | 4 = 2·2 + 0 | 0 |

MCD=2. El algoritmo no factoriza a y b; utiliza divisiones repetidas. El número de etapas es logarítmico en el menor entero positivo, con secuencias tipo Fibonacci como escenario de muchas etapas. Costo en bits depende de aritmética.

## Identidad de Bézout

El algoritmo extendido encuentra u,v enteros: $au+bv=d$, donde d=gcd(a,b). Sustituimos restos hacia atrás:

$2=6-4=6-(10-6)=2\cdot6-10=2\cdot46-9\cdot10=47\cdot46-9\cdot240$.

Por tanto u=−9, v=47. Los coeficientes no son únicos; todos los ajustes que mantienen combinación son válidos. El código mantiene simultáneamente dos restos y sus coeficientes, en lugar de almacenar historial para sustituir manualmente. Revisa cada iteración: si $r_0=u_0a+v_0b$ y $r_1=u_1a+v_1b$, el nuevo resto $r=r_0-q r_1$ mantiene coeficientes $u_0-q u_1$, $v_0-qv_1$. Signos de entradas negativas se corrigen al final.

## Inverso modular

Un inverso de a módulo m es x tal que $ax\equiv1\pmod m$. Existe **si y solo si** gcd(a,m)=1. Si existe, $ax+my=1$ por Bézout; reducir módulo m produce x. A la inversa, de $ax=1+km$ todo divisor común debe dividir 1.

Ejemplo 17 módulo 3120. División 3120=183·17+9; 17=1·9+8; 9=1·8+1. Sustitución: 1=9−8=2·9−17=2·3120−367·17. Inverso es −367 mod 3120=2753. Verifica 17·2753=46801=15·3120+1. Para 6 mod 15, gcd=3 y no hay inverso. Nunca «resolver» con a/m en coma flotante: son operaciones distintas. Fracciones modulares son abreviatura de multiplicación por inverso cuando existe.

## Teorema chino del resto (CRT)

Para módulos positivos coprimos m,n, el sistema $x\equiv a\pmod m$, $x\equiv b\pmod n$ determina una clase módulo mn. Escribir $x=a+mt$. Al imponer segundo, $mt\equiv b-a\pmod n$; invertir m en n:
 
$t\equiv(b-a)m^{-1}\pmod n$, luego $x=a+mt\bmod mn$.

Ejemplo x≡2 mod3, x≡3 mod5. Inverso de 3 mod5=2, t=(3−2)·2=2 mod5. x=2+3·2=8. Todos los resultados 8+15k satisfacen ambas. La aplicación entre residuos mod15 y pares mod3,mod5 es biyectiva: hay 15 pares posibles y 15 clases. Esto permite descomponer cálculos en módulos más pequeños y recombinar, concepto que aparece en implementaciones optimizadas de RSA; los detalles de implementación segura son otra competencia. Para módulos no coprimos puede existir solución si los residuos son compatibles módulo gcd, pero no unicidad módulo producto; nuestro algoritmo rechaza todos esos casos, no afirma que todos sean incompatibles.

## Implementación y propiedades

[modular.py](codigo/modular.py) contiene egcd, inverso, potencia y crt. Las pruebas comparan gcd y pow estándar, exhaustivamente para dominios pequeños definidos, y verifican identidad de Bézout, inverso y residuos de CRT. No sustituyen razonamiento general, ni prueban tiempo constante. Los rangos se acotan, CRT limita el producto, no se leen claves. Los ejemplos se pueden resolver enteramente a mano y comparar resultado. Evitar el uso de estas rutinas de aula en sistemas criptográficos.

**Consolidación:** hallar gcd(99,78) y coeficientes; inverso de 7 mod19; resolver x≡3 mod7 y x≡6 mod11. Justifica por qué m,n coprimos es crucial para el algoritmo. **Práctica:** [09-C](laboratorios/09C-euclides.md). **Fuentes:** R112, R113.
