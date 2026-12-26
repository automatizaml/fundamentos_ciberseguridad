# 11. Cero fallas en muestra no significa cero riesgo

[Índice](README.md)

**Objetivo: calcular incertidumbre y límites probabilísticos.**

## Desarrollo

Si observaciones Bernoulli independientes con probabilidad constante p de falla y muestra aleatoria, P(0 fallas)=(1-p)^n. Límite unilateral superior al nivel C=0,95, resolviendo (1-p)^n=0,05: p_U=1-0,05^(1/n). n=30: 9,50%; n=100: 2,95%; no se observó fallo, pero compatible con tasa no nula. No es probabilidad posterior de que p sea menor, sino procedimiento frecuentista con cobertura bajo supuestos. Regla de tres 3/n aproximada para 95%.

En auditoría frecuente los supuestos no se cumplen: selección dirigida, dependencias entre eventos, población finita muestreada sin reemplazo, probabilidad variable por estrato, cambios temporales. No usar fórmula para generalizar pruebas dirigidas ni para certificar ausencia de vulnerabilidad. Censo de una población definida tampoco garantiza ausencia fuera del periodo.

El código zero_upper valida n entero positivo y confianza entre 0 y1. Mostrar dos tamaños e interpretar. Registrar intervalo de tiempo, unidad y método. No ocultar desconocidos.

## Práctica y referencias

Ejercicio: calcula n=50 con fórmula, interpreta qué se puede decir y qué no; comparar muestra de 30 cuentas no representativa con control de revocación. Referencia: derivación binomial elemental, 53A contexto de cobertura.

[Fuentes oficiales](referencia/fuentes.md).
