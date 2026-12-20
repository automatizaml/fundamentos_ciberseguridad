# 9.2 — Aritmética modular y exponenciación eficiente

[Índice](README.md) · [Anterior](01-bits-y-modelos.md) · [Siguiente](03-euclides-crt.md)

**Objetivos:** operar en clases de congruencia, entender propiedades de los residuos y calcular potencias grandes por cuadrados repetidos.

## División y congruencia

Para entero a y módulo m positivo, existe una única pareja q,r tal que $a=qm+r$, con $0\le r<m$. En Python a//m produce q y a%m produce r para m positivo. Ejemplo: -7=−2·5+3; residuo 3. Otros lenguajes pueden usar truncamiento del cociente hacia cero y devolver -2 como resto; verificar contrato antes de portar código. El residuo canónico evita representar una misma clase con varios enteros.

Se escribe $a\equiv b\pmod m$ cuando m divide a−b. Por ejemplo 17≡2 (mod 5), 12≡−3 (mod 5). Las clases de congruencia son conjuntos infinitos de enteros pero el cociente tiene m clases, representadas por 0,...,m−1. Es una relación de equivalencia: reflexiva, simétrica y transitiva. Operaciones bien definidas sobre clases:
 
- $(a+b)\bmod m = ((a\bmod m)+(b\bmod m))\bmod m$.
- $(ab)\bmod m = ((a\bmod m)(b\bmod m))\bmod m$.
- La resta y las potencias con exponente entero no negativo respetan congruencia.

| Cálculo | Reducción |
|---|---|
| 17 + 22 mod 7 | 39 mod 7 = 4 |
| 17 · 22 mod 7 | (3·1) mod 7 = 3 |
| −13 mod 7 | 1 |
| 4·3 mod 12 | 0 aunque los factores no son 0 |

Ese último ejemplo es divisor de cero. No podemos cancelar arbitrariamente: 3·1 ≡ 3·5 mod 12, pero 1 no es congruente con 5 mod 12. La multiplicación por un factor que no es invertible pierde distinciones. Si m es primo, todo residuo distinto de cero tiene inverso; con m compuesto no todos.

## Exponenciación modular

Calcular $a^e$ completo y luego modular puede crear un entero gigantesco. El algoritmo por cuadrados repetidos conserva residuos, y explota la representación binaria de e. Si e es impar, se multiplica acumulador por base actual; luego cuadramos base proporcionalmente a cada bit y desplazamos e. Invariante: si al inicio necesitamos $a_0^{e_0}\bmod m$, en cada iteración producto $r\cdot a^e$ representa ese valor módulo m. Si e par, $a^e=(a^2)^{e/2}$; si impar, extracción de un factor a. Al terminar e=0, r es resultado.

Ejemplo 7^13 mod 19, exponente 13=1101 binario, iteración desde bit menos significativo:

| e restante | r antes | a antes | bit | r después | a cuadrado mod19 | e nuevo |
|---:|---:|---:|---:|---:|---:|---:|
| 13 | 1 | 7 | 1 | 7 | 11 | 6 |
| 6 | 7 | 11 | 0 | 7 | 7 | 3 |
| 3 | 7 | 7 | 1 | 11 | 11 | 1 |
| 1 | 11 | 11 | 1 | 7 | 7 | 0 |

Resultado 7. Se realizan a lo sumo ~log2(e)+1 iteraciones, en vez de e multiplicaciones. Esto no significa que toda la operación tenga costo O(log e) en bits: cada multiplicación/reducción depende del módulo y del algoritmo. Además, nuestro código tiene ramas dependientes del exponente, **no es de tiempo constante**; no usar para exponentes secretos ni material criptográfico. Python pow(a,e,m) optimiza aritmética y sirve como comprobación funcional, no garantiza ejecución de tiempo constante para claves.

Si e=0, se devuelve identidad multiplicativa 1 mod m (incluye 0^0 como convención computacional de producto vacío). Para exponentes negativos se requiere inverso de base; el modelo potencia exige e≥0. Python reciente permite pow(a,-1,m) para inverso si existe, pero la teoría determina la condición de existencia. El módulo m=1 no se usa aquí: queda un anillo trivial de una clase; los ejercicios requieren m≥2.

## De la congruencia a criptografía

La operación modular proporciona un universo finito manejable. AES utiliza una aritmética de campo sobre polinomios binarios en varias operaciones, no solamente enteros mod 256. RSA y Diffie–Hellman clásicos emplean otras estructuras algebraicas; para comprenderlas aprenderemos a calcular inversos, orden de elementos y subgrupos. No basta usar un número primo «grande» a mano: parámetros de protocolos normalizados incluyen condiciones de seguridad propias.

[modular.py](codigo/modular.py) utiliza enteros con rango acotado, m≤10^12, e≤10^12. Esta cota mantiene el laboratorio enfocado; no garantiza seguridad y no se debe aumentar para crear primitivas reales. Verifica la igualdad con pow usando casos variados. Un parámetro arbitrario que pasa validación de sintaxis puede seguir siendo criptográficamente incorrecto.

**Consolidación:** calcula 5^11 mod 17 por cuadrados repetidos; explica la diferencia entre a%b y a//b, y por qué en congruencia no se divide siempre. **Práctica:** [09-B](laboratorios/09B-modular.md). **Fuentes:** R112, R113.
