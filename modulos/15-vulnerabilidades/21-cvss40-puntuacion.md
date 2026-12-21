# 15.21 — CVSS 4.0: algoritmo de puntuación, paso a paso

[Índice](README.md) · [Clase de equivalencia](13-cvss40.md) · [Laboratorio R](laboratorios/R-puntuacion.md)

## 1. De una taxonomía ordinal a una puntuación

CVSS 4.0 no es una suma de impactos y probabilidades ni una adaptación de la ecuación de 3.1. Sus métricas representan condiciones técnicas cualitativas. FIRST agrupa vectores en clases de equivalencia, ordena clases por severidad y calibra puntuaciones representativas. El algoritmo de scoring usa valores tabulados e interpolación dentro de una clase; su diseño y su procedimiento exacto se describen en R245, §§ 8.2–8.3, y R253–R254. Una clase no representa necesariamente un único score.

El valor 8.7 no significa probabilidad de explotación del 87 %, ni una pérdida de 87 % del activo. Tampoco implica que 8.7 sea exactamente dos veces más grave que 4.35. El número se interpreta junto al vector completo, la nomenclatura, la revisión de datos y el contexto. EPSS responde otra pregunta: estimar probabilidad de explotación durante un horizonte. La prioridad de remediación incorpora factores adicionales.

## 2. Resolución de métricas efectivas

Antes de puntuar, se analiza el vector de manera estricta. Las métricas modificadas no X sustituyen sus originales base: por ejemplo, MAV:L sustituye AV:N internamente, sin eliminar el AV:N del vector publicado. E omitida o X se evalúa como A; CR, IR y AR omitidos o X se evalúan como H. Las métricas suplementarias no alteran el número. MSI:S o MSA:S representan Safety en el grupo de impactos posteriores, con significado diferente de S suplementaria.

La nomenclatura CVSS-B, CVSS-BT, CVSS-BE, CVSS-BTE informa qué grupos están definidos explícitamente. Agregar E:A puede cambiar la nomenclatura y no el número; lo mismo ocurre con declarar explícitamente CR:H, IR:H y AR:H. No es un error: coinciden con los valores efectivos por defecto. Un cambio ambiental no borra la evidencia que justificó la evaluación base.

Si los seis impactos efectivos VC, VI, VA, SC, SI y SA son N, el resultado es 0.0, antes de interpolar.

## 3. Tres estructuras de datos

Las tablas de referencia cumplen tres papeles distintos. En nuestro programa se leen como datos literales JSON adaptados desde tres archivos JS de la revisión indicada en R254. No se ejecuta JavaScript para calcular por Python. El código verifica los bytes usando la identidad Git del blob; se limita el tamaño y se rechazan claves repetidas. Esto comprueba identidad frente a una referencia fijada, no firma de un editor ni identidad de origen; obtener los datos de FIRST por un canal confiable.

| Archivo | Función | Identidad Git blob |
|---|---|---|
| cvss_lookup.js | S(M), valor de cada MacroVector M | aecacfc340aac0061308903d07ea60624d81f55a |
| max_composed.js | Máximos por grupo y clase | fc62609dcfa5bac5a74bc3d7fd908cf491d4817b |
| max_severity.js | Profundidad por grupo | f96f4076ef911542b0765232f05978e3874d7205 |

No se distribuyen estas tablas ni el código de FIRST con el material. La revisión de referencia es [c5b0d409ae9f57c44264c6ce5f27d89298e1d32a](https://github.com/FIRSTdotorg/cvss-v4-calculator/tree/c5b0d409ae9f57c44264c6ce5f27d89298e1d32a), licencia BSD-2-Clause de su proyecto. Véase la preparación del laboratorio R.

## 4. Grupos, máximos y distancia

Después de determinar M = EQ1 EQ2 EQ3 EQ4 EQ5 EQ6, hay cinco grupos de interpolación, no seis:

| Grupo | Métricas efectivas | Orden de severidad, mayor a menor |
|---|---|---|
| EQ1 | AV, PR, UI | AV N-A-L-P; PR N-L-H; UI N-P-A |
| EQ2 | AC, AT | AC L-H; AT N-P |
| EQ3+EQ6 | VC, VI, VA, CR, IR, AR | impactos H-L-N; requisitos H-M-L |
| EQ4 | SC, SI, SA | SC H-L-N; SI/SA S-H-L-N |
| EQ5 | E | A-P-U |

Para cada grupo, un máximo de clase debe dominar al vector actual componente por componente. Con una escala ordinal donde el valor más severo tiene índice cero, calculamos la distancia en pasos:

d_g = suma de (índice del valor efectivo − índice del valor máximo)

No se admite una diferencia negativa en ninguna componente: un máximo que no domina no sirve como punto de partida. Los órdenes no son distancias físicas ni probabilidades. La profundidad P_g es un dato tabulado: no contar a mano combinaciones como sustituto de P_g.

## 5. Vecino inferior inmediato

Para EQ1, EQ2, EQ4 y EQ5 se intenta incrementar el dígito correspondiente dejando los demás iguales. Si el identificador no existe en la tabla, ese grupo no contribuye a la reducción media.

EQ3 y EQ6 dependen entre sí. Las transiciones de la pareja (EQ3, EQ6) son:

| Pareja actual | Candidatos |
|---|---|
| 00 | 01 y 10: elegir mayor puntuación existente |
| 01 | 11 |
| 10 | 11 |
| 11 | 21 |
| 21 | sin candidato |

No se genera 20, porque EQ3=2 impide tener impacto H y por tanto EQ6=0.

## 6. Interpolación

Para los grupos con vecino existente N_g:

- Margen disponible: m_g = S(M) − S(N_g).
- Proporción de distancia: r_g = d_g / P_g.
- Reducción ponderada: a_g = m_g × r_g.
- Reducción media: suma(a_g) / cantidad de grupos con vecino existente.

Un grupo de distancia cero pero con vecino sí cuenta en el denominador. Un grupo sin vecino no cuenta, aunque su distancia sea positiva. No dividir por cinco automáticamente; tampoco excluir ceros. El resultado previo es S(M) menos la reducción media, acotado a [0,10]; se expresa finalmente a una décima.

## 7. Traza real reproducible del ejemplo 15.13

Vector didáctico:

```text
CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:L/VA:N/SC:N/SI:N/SA:N/E:P/CR:M
```

La clase es 001211, con valor 7.0. El máximo dominante para EQ3+EQ6 es VC:H/VI:L/VA:L/CR:M/IR:H/AR:H. La única distancia en este grupo es VA:L → VA:N, un paso. La profundidad es ocho pasos; su vecino 002211 vale 5.5. Reducción: (7.0 − 5.5) × 1/8 = 0.1875.

EQ1, EQ2 y EQ5 tienen vecino y distancia cero. EQ4 tiene distancia tres, profundidad cuatro, pero no vecino. El promedio es 0.1875 / 4 = 0.046875, y el resultado previo es 6.953125. La salida CVSS-BTE es 7.0. Véase la traza completa del programa para cada vecino y máximo. No se deben sumar diferencias de score base, threat y environmental por separado.

## 8. Precisión numérica y desempate

Las fracciones decimales no siempre se representan exactamente en punto flotante binario. En una frontera como 8.55, una ruta aritmética binaria puede quedar por debajo del empate matemático. Usar round de Python sin más tampoco reproduce Math.round de JavaScript. Nuestro programa muestra dos rutas: Decimal con 50 cifras de precisión y ROUND_HALF_UP, y la emulación de operaciones binarias de la implementación de referencia fijada (mismo orden de suma, escala, operaciones y desempate). El campo score emplea la segunda ruta para comparabilidad; score_decimal es diagnóstico, no una puntuación normativa alternativa. Decimal a precisión finita tampoco es aritmética racional exacta en general.

Un caso reproducido devuelve 8.55 en Decimal, 8.6 después del redondeo decimal y 8.5 en la referencia binaria. No es una diferencia en métricas. Véase [verificación](22-cvss40-verificacion.md).

## 9. Interpretación profesional

En una aplicación con múltiples tenants, una reducción de alcance por control comprobado puede justificar métricas modificadas; no basta la existencia nominal de un firewall o autenticación. Mantener evaluación base y contextual separadas, fecha de corte, versión del artefacto, responsable, revisión de calculador, evidencia y supuestos. Si faltan condiciones, no reducir score arbitrariamente. No cambiar E solo porque no se observan incidentes internos. No deducir automáticamente decisión de parche desde score.

**Práctica:** realiza R y S; reconstruye la reducción de EQ3+EQ6 manualmente, explica por qué hay cuatro términos del denominador, distingue clasificación y puntuación; registra un caso de diferencia de aritmética y conserva el vector. 
