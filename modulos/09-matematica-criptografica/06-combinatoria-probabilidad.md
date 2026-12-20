# 9.6 — Combinatoria, probabilidad y razonamiento bayesiano

[Índice](README.md) · [Anterior](05-grupos-y-campos.md) · [Siguiente](07-entropia.md)

**Objetivos:** calcular espacios combinatorios, distinguir probabilidad condicional e independencia, aplicar binomial y Bayes a observaciones de seguridad sin tratar estimaciones como certezas.

## Contar posibilidades

El principio multiplicativo cuenta combinaciones cuando se toman decisiones sucesivas: $n_1n_2\cdots n_k$. Si hay A símbolos y L posiciones, con repetición y tamaño fijo, A^L cadenas. Si se eligen k elementos distintos de n con orden, $P(n,k)=n!/(n-k)!$; si orden no importa, $C(n,k)=n!/[k!(n-k)!]$. Determinar qué eventos realmente son posibles antes de asignar probabilidad. Una fuente que selecciona solo códigos de una lista particular puede tener universo nominal grande pero soporte efectivo pequeño.

| Ejemplo ideal | Posibilidades |
|---|---:|
| Dos octetos | 256² = 65536 |
| Seis dígitos incluyendo ceros iniciales | 10^6 |
| Elegir ordenadamente 3 de 8 distintos | 8·7·6=336 |
| Elegir sin orden 3 de 8 | C(8,3)=56 |

Si todos son equiprobables, cada resultado tiene probabilidad 1/N. Pero una contraseña creada por personas, un identificador secuencial o un número relacionado con otro dato no son uniformes. No calcular fortaleza solo por alfabeto y longitud. Un identificador público puede necesitar evitar colisiones, no necesariamente ser secreto; para tokens y claves, incertidumbre ante adversario además de unicidad.

## Probabilidad

Para eventos A y B:
- $P(A^c)=1-P(A)$.
- $P(A\cup B)=P(A)+P(B)-P(A\cap B)$.
- $P(A\mid B)=P(A\cap B)/P(B)$ si P(B)>0.
- Independencia si $P(A\cap B)=P(A)P(B)$; no equivale a eventos mutuamente excluyentes.

Con moneda ideal, dos lanzamientos independientes: exactamente una cara, 2/4=1/2; al menos una cara, complemento de ambas cruces, 3/4. Pero si copiamos el primer resultado en el segundo, cada marginal sigue siendo 1/2 y la pareja solo toma CC o XX con probabilidad 1/2. Marginales uniformes no certifican independencia.

Distribución binomial: n ensayos Bernoulli independientes de igual probabilidad p, éxito exactamente k:
 
$$P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}.$$

El número esperado de éxitos es np. Para n=4,p=1/2,k=2, C(4,2)=6 y resultado 6/16=3/8. Al menos uno en n intentos independientes es $1-(1-p)^n$; p=0,1 son fronteras y n=0 devuelve 0. Si los intentos no son independientes, esa fórmula no necesariamente vale. En sistemas con rate limiting, revocación, estados o muestreo sin reemplazo, el modelo cambia; no usar esta operación para estimar ataques concretos. En un universo uniforme pequeño con k extracciones sin reemplazo, probabilidad de acertar un único elemento es k/N hasta k=N. Con reemplazo vale 1−(1−1/N)^k. Las diferencias son pedagógicas.

## Bayes y base rate

Para evento A (incidente) y alerta B:

$$P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B\mid A)P(A)+P(B\mid A^c)P(A^c)}.$$

En un universo ficticio de 10.000 observaciones, prevalencia de incidente 1%=100, sensibilidad 99%, falso positivo 5%. Esperamos 99 alertas verdaderas y 495 falsas de las 9900 normales. Entre 594 alertas, 99/594=1/6≈16,67%. Una alerta no equivale automáticamente a incidente. La especificidad sería 95% y no es precisión posterior. Este ejemplo no estima un sistema real ni implica que todas las alertas sean inútiles; muestra por qué el contexto y prevalencia importan. Si el denominador es cero, la probabilidad condicionada no está definida.

[probabilidad.py](codigo/probabilidad.py) usa Fraction, math.comb y límites de tamaño en dominios pequeños. Fracciones evitan que 0,1 se represente aproximadamente en binario; F(1,10) es exacto. Si se convierte desde float 0.1 se obtiene la fracción exacta de su representación binaria, no 1/10 en general. Elegir exactitud según tarea; logs y exponenciales pueden necesitar coma flotante y estabilidad numérica. Los tests verifican normalización binomial sumando términos de n pequeño y casos límite.

**Consolidación:** para 6 ensayos con p=1/4, calcula probabilidad de 0 y ≥1 éxitos; ¿por qué la fórmula exige independencia? Cambia prevalencia de Bayes a 10% y explica diferencia. **Práctica:** [09-F](laboratorios/09F-probabilidad.md). **Fuentes:** R112, R118.
