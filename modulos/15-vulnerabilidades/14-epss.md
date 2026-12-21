# 15.14 — EPSS: probabilidad, percentil, calibración y evaluación

[Volver al módulo](README.md) · [Laboratorio K](laboratorios/K-epss.md)

**Objetivos.** Interpretar probabilidades correctamente y calcular métricas de clasificación y calibración sin convertir EPSS en riesgo local.

EPSS de FIRST estima la probabilidad de que se observe explotación en la naturaleza de una vulnerabilidad identificada públicamente durante los siguientes 30 días. Publica puntuaciones actualizadas diariamente. Un valor 0.08 significa 8% de probabilidad estimada de ese evento poblacional en esa ventana, no que 8% de nuestros servidores serán comprometidos ni que haya un ataque actual. Un percentil 0.94 representa posición relativa aproximadamente por encima del 94% de la población puntuada de referencia. Ambos campos deben conservar fecha y versión de fuente, pues la distribución y los scores cambian.

No se multiplica CVSS por EPSS para obtener "riesgo real" sin un modelo explícito y calibrado. CVSS no mide dinero ni probabilidad; EPSS no mide probabilidad de afectación local, ni daño, ni eficacia de firewall. La probabilidad condicional de impacto en un SaaS requeriría estimar múltiples eventos y dependencias: aplicabilidad, acceso efectivo, éxito frente a controles, materialización de consecuencia. EPSS aporta una señal global, no todos esos factores.

## Base rate, umbral y matriz de confusión

Considérese un conjunto sintético de ocho vulnerabilidades y etiquetas observadas en una ventana histórica completa. No son EPSS reales. Fijamos las probabilidades al inicio, no usamos información futura.

| ID sim | p | y (actividad observada) |
|---|---:|---:|
| L1 | .80 | 1 |
| L2 | .60 | 0 |
| L3 | .40 | 1 |
| L4 | .20 | 0 |
| L5 | .10 | 0 |
| L6 | .05 | 1 |
| L7 | .02 | 0 |
| L8 | .01 | 0 |

Con umbral >= .40, seleccionamos tres filas como atención prioritaria del ejemplo. TP=2, FP=1, TN=4, FN=1. Cobertura/recall TP/(TP+FN)=2/3, precisión TP/(TP+FP)=2/3, esfuerzo (TP+FP)/N=3/8. Falso positivo aquí significa etiqueta de explotación no observada en la ventana, no falsedad de la vulnerabilidad. Falso negativo no implica que el equipo sufrió compromiso. Si el umbral es 0.0, cobertura =1 pero esfuerzo =1; precisión =3/8. Si el umbral es muy alto, esfuerzo puede bajar a cero, precisión queda no definida, no 0 ni 100%. El umbral depende de capacidad y objetivos, no es "regla oficial EPSS".

## Calibración

Calibración compara probabilidad media de un conjunto con la frecuencia observada. En un grupo grande con p cercano a 0.05, debería observarse una frecuencia próxima a 5%, sujeto a medición y variabilidad. No evaluar calibración con un solo caso ni interpretar una probabilidad pequeña como certeza de no evento. Para un conjunto con p asignadas p_i y etiquetas y_i, el Brier score es media de (p_i-y_i)^2; mide error cuadrático de probabilidades, menor es mejor con comparación válida. En este ejemplo el Brier es 0.214125. La suma de probabilidades 2.18 es conteo esperado de eventos en el conjunto; por linealidad de esperanza no requiere independencia. Pero P(al menos un evento) exige modelo conjunto, no se deduce de la suma. Eventos pueden estar correlacionados.

Una evaluación seria conserva corte temporal, horizonte de etiquetas, modelo, revisión y población. Evitar fuga de información: usar variables conocidas al generar predicción, y etiquetas posteriores. No separar aleatoriamente múltiples observaciones temporales de la misma vulnerabilidad sin considerar correlación. Datasets desbalanceados pueden dar alta accuracy a un clasificador que nunca selecciona ningún caso. Precision-recall, log-loss, Brier y calibración son más informativos, según meta.

## Práctica

[epss.py](codigo/epss.py) computa métricas de umbral y grupos de calibración con Decimal; no entrena ni reproduce FIRST EPSS, no obtiene información vigente. Las etiquetas son datos inventados. Repite con umbrales .05, .20, .40, .80 y 1.0. Documenta cobertura, precisión y esfuerzo. Analiza diferencia entre una cartera con muchos riesgos desconocidos y otra con p disponibles; no rellenar nulos con cero.

Referencias R247–R248 (FIRST EPSS).
