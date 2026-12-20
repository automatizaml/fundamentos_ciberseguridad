# 9.10 — Puente matemático a RSA y Diffie–Hellman

[Índice](README.md) · [Anterior](09-colisiones.md) · [Siguiente](11-curvas-elipticas.md)

**Objetivos:** explicar por qué potencias modulares pueden tener inversas en un contexto, razonar acuerdo de clave y separar igualdad matemática de seguridad criptográfica.

**Advertencia:** todos los números y exponentes de esta lección son diminutos, públicos y fijos. No hay claves utilizables; no cifrar datos, construir protocolos ni adaptar a producción. El módulo 10 tratará bibliotecas y esquemas normalizados.

## RSA como identidad algebraica

Para dos primos distintos p,q y n=pq, φ(n)=(p−1)(q−1). Si e es coprimo con φ(n), existe d inverso módulo φ(n), por lo tanto ed=1+kφ(n). Para residuo m coprimo con n, Euler da m^φ(n)≡1, así $(m^e)^d\equiv m\pmod n$. ¿Qué pasa si m es divisible por p o q? Se usa CRT: módulo p, si m≡0 entonces ambas potencias 0, si no, Fermat y divisibilidad de ed−1 por p−1 garantizan identidad. Igual módulo q. Al ser coprimos, coincidir en ambas implica igualdad mod n. En especificaciones modernas la relación de exponentes puede usar λ(n)=mcm(p−1,q−1), suficiente para congruencias. Distingue demostración de un esquema de seguridad.

Ejemplo p=5,q=11, n=55, φ=40, e=3, gcd(3,40)=1, d=27 (3·27=81≡1 mod40). Para residuo m=7, c=7³ mod55=13. r=13^27 mod55=7. En el ejercicio, p,q,d están escritos públicamente y universo minúsculo, no se oculta nada. [puente_clasico.py](codigo/puente_clasico.py) verifica para todos los 55 residuos la igualdad, incluso no coprimos. No produce ni acepta mensajes de servicio, no exporta claves.

Este RSA algebraico (textbook) **no es cifrado seguro**: carece de padding, aleatorización y mecanismos de seguridad propios del esquema. RSA normalizado usa construcciones específicas (p.ej. RSAES-OAEP, RSASSA-PSS) y parámetros/procedimientos de biblioteca. Firmar no equivale a «cifrar con clave privada»: firma valida mensaje definido por esquema, hashing, codificación, verificación y contexto. No confundir invertir permutación con seguridad de cifrado/firmas. La relación entre factoring y capacidad de resolver RSA depende de problemas matemáticos; no afirmar que invertibilidad general de RSA es demostrablemente equivalente a factorizar en todos los modelos.

## Diffie–Hellman (DH)

En grupo multiplicativo apropiado, base g y módulo p o parámetros acordados, exponentes a,b, se tienen X=g^a e Y=g^b. Entonces $(g^b)^a=(g^a)^b=g^{ab}$ en grupo. El exponente que genera un elemento público es problema de logaritmo discreto; en grupo adecuado y parámetros adecuados se cree difícil. Computar secreto compartido a partir de g^a,g^b es el problema computacional DH, y distinguirlo de aleatorio es otra hipótesis (DDH). No asumir equivalencia de todas esas hipótesis. El tamaño de grupo efectivo y su estructura importan; en módulo p primo se utilizan subgrupos con condiciones y órdenes adecuados, no basta que p sea primo.

```mermaid
sequenceDiagram
 participant A as Parte A
 participant B as Parte B
 Note over A,B: g y grupo acordados
 A->>B: X = g^a
 B->>A: Y = g^b
 Note over A: calcula Y^a
 Note over B: calcula X^b
 Note over A,B: igualdad algebraica, no autenticación
```

Ejemplo público de aula p=23,g=5,a=6,b=15: X=5^6 mod23=8, Y=5^15 mod23=19; 19^6 mod23=2 y 8^15 mod23=2. Coinciden. Cualquier alumno conoce exponentes y resultado: esto **no establece secreto real**. En un intercambio verdadero, no basta igualdad: se requieren autenticación de pares/identidad, validación de parámetros y elementos, derivación de clave (KDF), separación de propósitos, confirmación de contexto y controles de protocolo. Un intercambio sin autenticación no garantiza con quién se acordó clave. No se implementa interceptación ni manipulación de tráfico, ni se emplean claves reales.

## Limitaciones computacionales

Las potencias modulares de Python son cómodas para cálculo, no garantizan ausencia de filtraciones de tiempo/memoria. Implementar validación, evitar side channels, gestión de aleatoriedad, formatos de parámetros, protección de claves y protocolos seguros es difícil. Por eso en producción se priorizan algoritmos normalizados y bibliotecas mantenidas con API apropiada; no se debe reutilizar código didáctico. En TLS, normalmente se negocia suite y se autentica identidad/certificados, y las claves de sesión se derivan con protocolo; nunca inferir autenticación solo por acuerdo matemático. La migración hacia soluciones postcuánticas requiere agilidad y compatibilidad, tema del módulo 12.

**Consolidación:** verifica congruencia de 3·27 mod40, usa el argumento CRT para m=5 y explica por qué obtener el mismo resultado en ambos lados de DH no comprueba identidad del otro. **Práctica:** [09-J](laboratorios/09J-clasico.md). **Fuentes:** R112, R115, R126, R127.
