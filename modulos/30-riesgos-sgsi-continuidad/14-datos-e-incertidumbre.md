# 14 · Datos escasos, evidencia, censura y estimación de parámetros

**Competencia:** diferenciar ausencia de observaciones de evidencia de baja frecuencia.

En ciberseguridad, los incidentes registrados son una muestra sesgada: solo se ven los detectados y reportados, y no siempre se distingue evento de alerta. Supón N observado con detección d constante; si los eventos reales siguen Poisson y la detección es independiente, N observado tiene tasa λd. Estimar λ como N/(tiempo×d) muestra cómo una mala cobertura sesga. Si d es desconocida no hay identificación única de λ: tasa alta mal observada y tasa baja bien observada pueden explicar el mismo dato. No rellenes d con 100% por comodidad.

## Cero eventos no significa cero riesgo

Con Poisson de tasa desconocida λ y exposición T, observar cero tiene probabilidad exp(−λT). Un límite superior unilateral aproximado de 95% para cero es −ln(0,05)/T ≈ 2,996/T. Si T=3 años sin eventos observados con detección perfecta, límite ~0,999/año. Es un procedimiento frecuentista para una serie hipotética, no probabilidad del parámetro dado los datos. Si detección=0,5 bajo supuestos anteriores, exposición efectiva 1,5 y límite ~1,997/año. Si exposición no se puede medir, comunica incertidumbre sin inventar intervalo.

Para ensayos Bernoulli independientes, cero fallos en n ensayos da límite unilateral exacto 1−0,05^(1/n). Con 100 pruebas, ~2,95%; con 1000, ~0,299%. Pruebas dirigidas a endpoints específicos no son muestra aleatoria de la población; no permiten generalizar automáticamente.

## Actualización bayesiana

Un enfoque Beta-Binomial expresa creencia previa Beta(a,b) para p. Tras x fallos en n ensayos comparables, posterior Beta(a+x,b+n−x). Prior Beta(1,1), 0 fallos en 20: posterior Beta(1,21), media 1/22≈4,55%; probabilidad posterior p>0,1 = 0,9^21≈10,94%. La premisa de comparabilidad es decisiva. Un control nuevo cambia el mecanismo, así que no incorpores datos del control retirado como evidencia equivalente.

La distribución posterior describe incertidumbre sobre p. La distribución predictiva agrega variabilidad de futuros eventos. Si simulas una p distinta por evento puedes eliminar dependencia dentro de una realización anual que debería compartir contexto. Extrae una p anual externa y luego eventos condicionales según diseño.

## Registro de supuestos

| Dato | Qué registrar |
|---|---|
| incidentes | definición, deduplicación, período, detección |
| exposición | transacciones, usuarios, meses, alcance |
| expertos | método, fecha, rango, razones, conflicto |
| evidencia | control probado, cobertura, muestra, versión |
| proxy externo | comparabilidad y límites |

**Práctica:** [cero observados](laboratorios/L05-cero-observados.md) y [Bayes](laboratorios/L06-bayes.md). Compara 3 y 10 años, detección perfecta y parcial, y prior Beta(1,1) frente a Beta(2,8). En vez de escoger el resultado más conveniente, informa sensibilidad.
