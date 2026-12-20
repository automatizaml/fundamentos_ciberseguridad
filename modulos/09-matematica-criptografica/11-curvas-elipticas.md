# 9.11 — Curvas elípticas sobre campos finitos

[Índice](README.md) · [Anterior](10-puente-rsa-dh.md) · [Siguiente](12-postcuantica.md)

**Objetivos:** verificar puntos, identificar identidad/inverso, calcular suma y multiplicación escalar en curva pequeña y comprender por qué el problema de logaritmo discreto reaparece.

Una curva elíptica de forma corta de Weierstrass sobre F_p con p>3 se define mediante $y^2=x^3+ax+b\pmod p$, con discriminante no cero: $4a^3+27b^2\not\equiv0\pmod p$. No se trata de una elipse. Sobre números reales puede representarse como curva continua, pero sobre campo finito los puntos son pares discretos de residuos, más elemento neutro especial O (punto al infinito). El grupo de puntos usa **suma definida por fórmulas de la curva**, no suma ordinaria de coordenadas. Diferentes representaciones de curvas (Montgomery, Edwards, etc.) tienen fórmulas y protocolos específicos; no extrapolar las de Weierstrass.

## Curva de juguete

Elegimos p=17,a=2,b=2. $4·8+27·4=140$, 140 mod17=4≠0, no singular. G=(5,1) porque y²=1 y x³+2x+2=137≡1 mod17. El punto (1,1) no es válido: RHS5. El opuesto de (x,y) es (x,−y mod p), por simetría de ecuación; O es identidad. Así −G=(5,16).

En el modelo de curva fija, si P y Q son puntos distintos con x diferente, pendiente m=(y2−y1)/(x2−x1); si P=Q y y≠0, m=(3x1²+a)/(2y1). División significa multiplicar por inverso módulo p. Si x mismo y y opuesto, la suma es O; incluye tangente vertical con y=0. O+P=P. Para caso ordinario:
 
$$x_3=m^2-x_1-x_2\pmod p,\quad y_3=m(x_1-x_3)-y_1\pmod p.$$

Geométricamente una recta cruza un tercer punto y se refleja, intuición sobre reales que inspira fórmulas; el campo finito no contiene la curva continua. Se trabaja con inversos en F_p. 

## Cálculo manual

Para doubling de G, 3x²+a=77≡9 mod17. Denominador 2y=2, inverso 9, m=9·9≡13. x3=(13²−10) mod17 =159 mod17=6. y3=(13·(5−6)−1) mod17=−14 mod17=3. Por tanto 2G=(6,3). Para 3G=G+2G, pendiente=(3−1)/(6−5)=2; x3=4−5−6=−7≡10; y3=2·(5−10)−1=−11≡6. 19G=O en esta curva y 18G no es O; 19 es primo y G≠O, por tanto orden 19. Enumerar los puntos confirma que hay 18 puntos finitos y O. El orden del grupo no es el primo p=17. Cofactor: tamaño del grupo dividido por orden de subgrupo utilizado; aquí 1. En curvas reales, elección validada, parámetros, codificación y validación de puntos dependen del protocolo.

| Escalar | Punto |
|---:|---|
| 0 | O |
| 1 | (5,1) |
| 2 | (6,3) |
| 3 | (10,6) |
| 18 | (5,16) |
| 19 | O |

Multiplicación escalar kG se calcula por double-and-add: según bit k, sumar acumulador y duplicar punto. Igual que con potencias modulares, O(log k) operaciones de grupo, pero costo real depende de fórmulas, coordenadas y aritmética. Código afín usa inversos y ramas dependientes de k; **no tiempo constante**, no secret scalars, no protocolos criptográficos. Dado G,Q=kG, problema de logaritmo discreto elíptico es hallar k en subgrupo. Para pequeña curva, todos son enumerables; curvas normalizadas reales se eligen para resistencia conocida a ataques relevantes. ECC no se debe considerar resistente a Shor en modelo cuántico suficientemente capaz.

[curva.py](codigo/curva.py) valida puntos dentro de [0,p−1], implementa identidad, opuesto, fórmulas de suma y escalado de constantes, no implementa ECDSA/ECDH reales. Las pruebas verifican la ecuación, cierre, neutro, opuesto, orden y asociatividad sobre los 19 puntos del grupo pequeño. Un test exhaustivo de juguetes demuestra comportamiento ahí, no seguridad o exactitud de una librería productiva.

**Consolidación:** calcula opuesto de 2G y 2G+su opuesto. Verifica coordenadas de 3G en ecuación. ¿Por qué p y orden de G son valores distintos? **Práctica:** [09-K](laboratorios/09K-curva.md). **Fuentes:** R112, R116, R115, R127.
