# 07. Muestreo, diseño estadístico y límites de inferencia

## Objetivos

Calcular la probabilidad de no observar defectos en una muestra aleatoria sin reemplazo, elegir un tamaño según objetivo explícito, entender sesgo, incertidumbre y estratificación. Prerrequisitos: probabilidad básica del módulo 09.

## 1. Marco poblacional

No se puede inferir cobertura de una población que no se ha definido. Si el inventario describe 100 configuraciones de máquinas de aula, los 100 IDs válidos constituyen el marco. Si faltan máquinas sin agente de inventario, entonces la muestra solo representa el marco disponible, no todas las máquinas. Si el estado cambia entre la selección y la prueba, el muestreo pretende una instantánea cuya versión y fecha hay que conservar.

Tipos de selección: censar una población pequeña; aleatoria simple sin reemplazo (cada subconjunto de tamaño n tiene igual probabilidad); estratificada (se divide por criticidad, versión o función, y se selecciona dentro de los estratos); deliberada por riesgo (puntos críticos, no generalizable estadísticamente); casos límite. La selección basada en riesgo no tiene por qué ser aleatoria, pero no se pueden aplicar intervalos como si lo fuera. Diferenciar unidad de muestreo (máquina), unidad de observación (regla, proceso o caso) y unidad de inferencia (población de máquinas o control).

## 2. Modelo hipergeométrico

Sea N población, D objetos con un defecto definido, n selección uniforme sin reemplazo. La probabilidad de seleccionar exactamente k defectuosos es:

```math
P(X=k)=\frac{\binom{D}{k}\binom{N-D}{n-k}}{\binom{N}{n}}
```

Tenemos denominador que cuenta todas las selecciones posibles de n objetos; numerador elige k entre D y n-k entre los restantes. Para cero defectos:

```math
P(X=0|D)=\frac{\binom{N-D}{n}}{\binom{N}{n}}
```

La probabilidad es 0 si n>N-D y D>0. Cuando D=0, la probabilidad de no observar defectos es 1 para cualquier muestra, pero no sabemos D antes de medir. Elegimos D_0 significativo según el contexto, por ejemplo «si al menos cinco de cien configuraciones tienen defecto, queremos que la probabilidad de omitirlo sea como máximo 5%». Como la probabilidad de cero decrece con D y n, basta evaluar D=D_0.

Con N=100, D_0=5, alfa=0,05, el tamaño mínimo es n=45. Para n=45, la probabilidad exacta de omisión es 0,046206...; n=44 no satisface el criterio. No significa «95% seguro» ni certifica que no hay defectos. Es un diseño condicional si la selección es uniforme y la prueba detecta perfectamente el defecto en cada objeto. La aproximación binomial (1-D/N)^n modela reemplazo o población grande y puede ser conservadora respecto del muestreo sin reemplazo en este caso.

El código [muestreo.py](codigo/muestreo.py) usa combinaciones enteras y Fraction, evita redondeo en la comparación con alfa y busca el mínimo mediante bisección. Cada evaluación del cociente puede ser costosa con N enorme; se usa solo para fixtures pequeños. Una semilla reproducible sirve a enseñanza, no se debe utilizar para anticipar selección en un entorno adversarial. En una evaluación real se protege la integridad del marco y se documenta el método.

## 3. Inferencia posterior y error de detección

Si se toman 30 observaciones independientes con modelo Bernoulli y ninguna positiva, la regla aproximada de tres estima un límite superior unilateral de 95% cercano a 3/n para tasas pequeñas. Un intervalo Wilson bilateral 95% para x=0,n=30 tiene límite superior aproximado 0,1135, no cero. Son métodos distintos; usar el que corresponde al diseño y declarar el nivel y supuestos. No aplicar Wilson automáticamente a una selección deliberada o dependiente de dispositivos idénticos. Las observaciones correlacionadas reducen información.

Cuando la prueba tiene sensibilidad imperfecta, no observar defectos puede significar que la muestra incluyó alguno pero no lo detectó. Supongamos condicionalmente sensibilidad s por defecto, independiente entre objetos y sin falsas alarmas: la probabilidad total de cero detecciones es la suma sobre k de P(X=k)(1-s)^k. Con s=1 vuelve la fórmula anterior. En la práctica la sensibilidad no siempre se conoce; se prueba con fixtures etiquetados, y la incertidumbre se reconoce. El modelo no mide adversarios ni probabilidad de intrusión.

## 4. Estratificación y cobertura de funciones

Si 2 activos son esenciales y 98 de apoyo, examinar solo aleatoriamente 45 puede omitir ambos esenciales. Una estrategia deliberada es censar los 2 críticos y aleatorizar una población de 98 distinta; reportar estratos por separado. Si cuatro máquinas comparten imagen, medir la configuración de una imagen aporta evidencia común, pero configuración efectiva por máquina, versión y runtime pueden diferir. No contar cuatro clones como cuatro pruebas independientes sin justificación.

Diseñar un muestreo reproducible: congelar inventario, definir defecto, estratos, criterios de inclusión, mecanismo de selección, tamaño y tratamiento de faltantes; no sustituir silenciosamente los inaccesibles por otros. Si el caso falló por problema del evaluador, queda indeterminado; un reemplazo autorizado puede ser útil pero cambia diseño. Verificar cobertura por función y por ambiente, no solo por número.

## 5. Casos de consolidación

- N=10, D=1, n=3: P(omitir)=7/10. Con n=10 se detecta el defecto si la prueba es perfecta.
- N=100, D_0=1: para P(omitir)<=0,05 se requiere n>=95. Es mucho más exigente detectar un defecto aislado que cinco.
- Seleccionar los 10 activos con mayor riesgo y obtener cero fallos: excelente para esos casos concretos, no permite calcular una tasa poblacional con la fórmula aleatoria.
- 0 casos ejecutados: cobertura N/D si no hay aplicables, 0% si hay aplicables; no seguridad 100%.

**Práctica:** [Laboratorio E](laboratorios/E-muestreo.md). Calcula tamaños para distintos D y alfa, verifica monotonía. Explica por qué la probabilidad de omitir no es una probabilidad posterior de existencia de un defecto. [Siguiente](08-oraculos.md).
