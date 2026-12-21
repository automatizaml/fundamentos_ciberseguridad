# 15.12 — CVSS 3.1 temporal y ambiental: contexto, no riesgo total

[Volver al módulo](README.md) · [Laboratorio I](laboratorios/I-cvss31.md)

**Objetivos.** Descomponer factores temporales, requisitos de negocio y métricas modificadas; rastrear el resultado con dobles redondeos.

Base describe características intrínsecas de la vulnerabilidad según las reglas del estándar; temporal incorpora información cambiante como madurez de código de explotación (E), nivel de remediación (RL) y confianza del reporte (RC). El nombre de la primera métrica no autoriza intentar explotación. Se usa información pública documentada, no ejecución. Ambiental aplica requisitos de C,I,A y métricas base modificadas para expresar el contexto de un entorno específico. No se inventa información faltante.

## Temporal

Para el ejemplo de 9.8 del capítulo anterior, seleccionamos hipotéticamente E:F, RL:O, RC:C. Pesos 0.97, 0.95 y 1, respectivamente. Multiplicamos el base ya redondeado: 9.8 * 0.97 * 0.95 = 9.0307; roundup = 9.1. RL indicar corrección oficial disponible no significa desplegada. Un factor de confianza no equivale a confianza de nuestro inventario; refiere al reporte según norma. E:X, RL:X, RC:X son no definidos, con factor 1; no significan ausencia de explotación o falta de corrección. Estas métricas no son EPSS.

| Grupo | Valores de factores |
|---|---|
| E X,H,F,P,U | 1, 1, .97, .94, .91 |
| RL X,U,W,T,O | 1, 1, .97, .96, .95 |
| RC X,C,R,U | 1, 1, .96, .92 |

## Ambiental

CR, IR y AR toman factores X/M = 1, H=1.5, L=.5. Las métricas modificadas MAV, MAC, MPR, MUI, MS, MC, MI, MA usan la escala correspondiente; X hereda la base. Es fundamental usar el scope modificado para el peso MPR, no el original. Por ejemplo, un requisito alto de confidencialidad en un servicio documental resalta esa dimensión, pero no es cifra monetaria ni clasificación legal. Un requisito bajo no demuestra ausencia de impacto.

Se define un subscore modificado (MISS) con C, I y A modificadas multiplicadas por CR, IR y AR, y un límite superior 0.915:

```text
MISS = min(.915, 1-(1-CR*MC)(1-IR*MI)(1-AR*MA))
MI_U = 6.42*MISS
MI_C = 7.52*(MISS-.029)-3.25*(MISS*.9731-.02)^13
ME = 8.22*MAV*MAC*MPR*MUI
si MI<=0: 0
si MS=U: roundup(roundup(min(10, MI+ME))*E*RL*RC)
si MS=C: roundup(roundup(min(10, 1.08*(MI+ME)))*E*RL*RC)
```

Aquí la sigla MI en el texto de fórmulas representa impacto modificado, distinto del campo vectorial MI (Modified Integrity); código usa `mi` para el subscore numérico. El exponente 13 y factor .9731 son del ambiental 3.1, no copiar fórmula base. Además se aplica primero roundup de la parte ambiental intrínseca y después nuevamente al producto temporal.

Ejemplo anterior con E:F/RL:O/RC:C, CR:H y MAV:L (las demás X). MISS llega al límite 0.915, impacto modificado 5.8743, explotabilidad modificada aproximadamente 2.5151, subtotal 8.3894, roundup 8.4. Producto temporal 8.4*.97*.95 = 7.7406, roundup 7.8. Base 9.8, temporal 9.1, ambiental 7.8. No es válido declarar MAV:L sólo porque el servicio está detrás de un firewall; para asignar métricas modificadas hay que seguir su semántica oficial y justificar el perfil ambiental. El número es ejercicio hipotético.

## Validar y comunicar

Registrar el vector base, contexto modificado, justificación de cada valor, autoridad/fecha, versión del cálculo y artefacto. Si aún desconocemos una métrica, mantener X o no reportar puntuación contextual hasta resolver. El módulo permite experimentar alterando únicamente vectores didácticos; no sustituye el calculador de referencia. Para un comité, comunicar además aplicabilidad, impacto de negocio, controles, señales de explotación, esfuerzo y plazo.

Ejercicio: conserva base y cambia CR de H a L; luego coloca MC=MI=MA=N en un escenario teórico. ¿Por qué el resultado cero ambiental no prueba que el defecto desapareció del código? Referencias R243–R244.
