# 15.11 — CVSS 3.1: cálculo base desde las métricas hasta el número

[Volver al módulo](README.md) · [Laboratorio I](laboratorios/I-cvss31.md)

**Objetivos.** Interpretar vector base correctamente, calcular ISS, Impact y Exploitability y comprobar la puntuación con trazas decimales.

CVSS cuantifica severidad técnica según características de una vulnerabilidad. No predice la probabilidad de explotación, no mide pérdida monetaria, no incluye automáticamente exposición de nuestro VPS, uso de credenciales, datos de nuestros clientes ni controles. Un vector explica por qué sale un número; una puntuación sin versión, vector, fuente y fecha pierde significado. Dos vulnerabilidades de 7.5 pueden tener perfiles muy diferentes. CVSS 3.1 divide métricas en base, temporal y ambiental.

## Métricas base

| Abrev. | Dimensión | Opciones | Pregunta |
|---|---|---|---|
| AV | Vector de acceso | N, A, L, P | Naturaleza del acceso requerido: red, adyacencia, local, física |
| AC | Complejidad | L, H | ¿Existen condiciones fuera del control que complican el aprovechamiento? |
| PR | Privilegios previos | N, L, H | ¿Qué privilegios hacen falta antes de la condición? |
| UI | Interacción de usuario | N, R | ¿Se requiere participación de otra persona? |
| S | Alcance | U, C | ¿Atraviesa una autoridad de seguridad? |
| C | Confidencialidad | H, L, N | Magnitud de impacto de confidencialidad |
| I | Integridad | H, L, N | Magnitud de impacto de integridad |
| A | Disponibilidad | H, L, N | Magnitud de impacto de disponibilidad |

No leer AV:N como "Internet público" sino como acceso de naturaleza de red según estándar. No reducir AC a esfuerzo subjetivo o ausencia de herramientas. PR se refiere a privilegios previos, no lo que se obtendría luego. Scope C no significa simplemente dos procesos, dos hosts o contenedores; se refiere al cruce de autoridad de seguridad. El estándar base asume configuración vulnerable cuando corresponda; el entorno propio es una pregunta distinta. En el ejercicio se usan combinaciones hipotéticas y se trabaja con los pesos normativos numéricos, sin instrucciones de explotación.

## Fórmula y pesos

Los valores de AV(N,A,L,P) son 0.85, 0.62, 0.55 y 0.20. AC(L,H) usa 0.77 y 0.44. UI(N,R) usa 0.85 y 0.62. PR(N,L,H) con Scope U: 0.85, 0.62, 0.27; con Scope C: 0.85, 0.68, 0.50. Cada uno de C/I/A(H,L,N) usa 0.56, 0.22, 0.0. Son pesos convencionales, no probabilidades.

Notación algebraica basada en FIRST CVSS 3.1 §7:

```text
ISS = 1 - (1-C)(1-I)(1-A)
impacto_U = 6.42 ISS
impacto_C = 7.52(ISS - .029) - 3.25(ISS - .02)^15
explotabilidad = 8.22 AV AC PR UI
si impacto <= 0: 0
si alcance U: roundup(min(10, impacto + explotabilidad))
si alcance C: roundup(min(10, 1.08(impacto + explotabilidad)))
```

Se trata de una función matemática parametrizada para valores categóricos. ISS combina tres dimensiones de modo no aditivo; dividir score por 10 no lo convierte en una probabilidad. El techo a décimas es específico del estándar. Por ejemplo, roundup(4.02)=4.1; en 4.0 exacto permanece 4.0. El apéndice A sugiere estabilizar la representación multiplicando por 100000 y redondeando al entero cercano, luego aplicar techo mediante enteros. Python Decimal evita errores de representación binaria comunes y permite alta precisión para las potencias.

## Trazado manual

Vector de aula `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`.

- ISS = 1 - 0.44^3 = 0.914816.
- Impacto = 6.42 * 0.914816 = 5.87311872.
- Explotabilidad = 8.22 * 0.85 * 0.77 * 0.85 * 0.85 = 3.887042775.
- Suma = 9.760161495; redondeo superior a décimas: **9.8**.

Cambiar únicamente I y A a N reduce ISS a 0.56, impacto a 3.5952 y suma a 7.482242775; resultado 7.5. Con C,I,A todas N la función retorna 0 sin importar el término de explotabilidad. Estos valores son ejemplos de severidad hipotética, no clasificación de vulnerabilidad actual.

| Score | Grupo cualitativo |
|---|---|
| 0.0 | Ninguno |
| 0.1–3.9 | Bajo |
| 4.0–6.9 | Medio |
| 7.0–8.9 | Alto |
| 9.0–10.0 | Crítico |

El [programa CVSS 3.1](codigo/cvss31.py) valida vector, pesos, versiones, duplicados, métricas base obligatorias y orden libre. Devuelve trazas intermedias, base, temporal y ambiental. Se comprobaron 2.592 combinaciones base (4*2*3*2*2*3*3*3) respecto de rango y precisión de décimas; además se contrastaron resultados 6.4 y 3.1 de métricas publicadas en FIRST Examples secciones 3 y 4. Esto no equivale a validación exhaustiva frente al calculador oficial, especialmente para el grupo ambiental. Revalidar antes de uso operativo.

**Ejercicio.** Recalcula 9.8 a mano y en Python. Compara I/A N y S:C; explica el cambio de peso PR y por qué los controles locales deben modelarse aparte. Referencias R243–R244.
