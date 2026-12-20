# 12. Señales, falsos positivos, falsos negativos y deduplicación

## Objetivos

Interpretar salidas automatizadas con sentido estadístico, agrupar señales sin perder evidencia y convertir una observación en un candidato con validación proporcional. Los detectores y CVE se profundizarán en módulo 15.

## 1. Señal no es conclusión

Una herramienta puede observar una versión, una configuración, un patrón en código o un comportamiento. Cada señal incorpora supuestos: producto identificado correctamente, componente desplegado, versión afectada, configuración relevante, criterio de aplicabilidad, estado actual de corrección. Algunas distribuciones mantienen una versión aparente y aplican parches específicos; una comparación ingenua de cadenas puede generar falsos positivos. Otras debilidades no tienen identificador público, por ejemplo una regla de negocio. La ausencia de señal puede significar falta de cobertura.

Flujo: señal → candidato con evidencia y versión → comprobación de aplicabilidad → confirmación/falso positivo/no aplicable/indeterminado → tratamiento. Nunca convertir una lista automática en informe de hallazgos confirmados. Si la confirmación exige una acción no autorizada, marcar pendiente o indeterminada y revisar alcance. No usar una prueba destructiva para elevar confianza. Recopilar evidencia mínima suficiente mediante métodos acordados.

## 2. Matriz de confusión

Sea una población de fixtures etiquetados independientemente. TP: positivos correctos; FP: señales sin defecto; TN: negativos correctos; FN: defectos no señalados. Para N=1000 y 10 defectos reales, un detector con sensibilidad 90% y especificidad 90% marca:

| | Defecto sí | Defecto no |
|---|---:|---:|
| Señal sí | TP=9 | FP=99 |
| Señal no | FN=1 | TN=891 |

- Sensibilidad = TP/(TP+FN) = 9/10=90%.
- Especificidad = TN/(TN+FP) = 891/990=90%.
- Precisión positiva = TP/(TP+FP) = 9/108=8,33%.
- Prevalencia = (TP+FN)/N=1%.
- Exactitud = (TP+TN)/N=90%.

Un detector con 90% de exactitud puede tener precisión de señales muy baja si los defectos son raros. Un detector que marca todo negativo tendría 99% de exactitud pero detectaría cero defectos. Por eso se exige claridad de métrica, población y verdad independiente. El cálculo Bayesiano P(D|+) = sens·prev / (sens·prev + (1-esp)(1-prev)) muestra dependencia de la tasa base. No utilizar estos números de aula como rendimiento de herramienta real. Las métricas de verdad no se estiman directamente con alertas no verificadas. Separar muestra etiquetada de evaluación y denominadores nulos; el modelo devuelve None si no hay denominador.

## 3. Confirmar sin exagerar

Un candidato debe tener al menos asset, componente, build, técnica, evidencia, requisito potencial, observación y limitación. La revisión confirma aplicabilidad de la señal, verifica que la evidencia no pertenezca a otro build y contrasta con criterio. Ejemplo: dos herramientas apuntan a la misma cabecera faltante en el mismo fixture. Son dos observaciones de una condición y probablemente un hallazgo, no dos vulnerabilidades. Si una prueba independiente concluye desviación, puede elevar confianza. Si las herramientas dependen del mismo parser o feed, no son dos fuentes independientes.

Una observación puede afectar dos recursos con distinta causa. Agrupar por demasiados pocos campos une problemas independientes; por demasiados separa el mismo defecto. [triage.py](codigo/triage.py) agrupa por (activo, componente, control, build), conserva todas las alertas dentro del grupo. Es una clave didáctica, no un identificador universal. En una operación real hay que considerar causa, ruta lógica, referencia, despliegue y dueño; revisar manualmente grupos. No fusionar hallazgos entre builds sin relación explícita.

## 4. Estado de aplicabilidad

- Confirmado: evidencia directa y criterio coinciden; se declara solo ese alcance.
- Falso positivo: la afirmación concreta fue refutada con evidencia (no equivale a ausencia de otros defectos).
- No aplicable: requisito o vulnerabilidad no afecta el contexto por motivo sustentado.
- Indeterminado: faltan datos de versión, build o comportamiento.
- Duplicado: se conserva observación y se vincula al candidato canónico, sin pérdida.

Falso negativo: típicamente solo se identifica con verdad de referencia independiente; no se puede contar automáticamente por detector. Si un examen manual revela desviación no detectada, se registra la brecha de método, se revisa la cobertura y se mejora la detección. No aumentar actividad de forma no autorizada para intentar mejorar sensibilidad.

## 5. Costos y decisiones

Si revisar una señal requiere 10 minutos, 108 señales consumen 1080 minutos (18 horas); solo 9 serían verdaderas en el escenario sintético. Ajustar umbrales depende del costo de omisión, de revisión y del impacto del activo. Candidato crítico se valida primero sin tratarlo como hecho; riesgo de daño por la propia prueba puede requerir alternativa documental. No usar precisión promedio para descartar señales individuales. El objetivo es gestionar incertidumbre, no maximizar un contador.

**Práctica:** [Laboratorio J](laboratorios/J-triage.md). Cambia prevalencia y comprueba precisión; reproduce agrupación por build. Dibuja matriz de confusión y explica qué información falta de una herramienta no evaluada. [Siguiente](13-http.md).
