# 10. Muestreo estratificado y criticidad

[Índice](README.md)

**Objetivo: evitar que un grupo pequeño y crítico quede invisible.**

## Desarrollo

Estratificación divide población en grupos disjuntos definidos antes de selección. Por ejemplo administradores y usuarios básicos, o tenant por servicio. En cada estrato seleccionar muestras por cuota y registrar denominadores. Si se sobrerrepresenta admin por riesgo, tasa agregada simple no estima tasa general sin pesos y supuestos; no promediar porcentajes por estrato de distinto tamaño. 

Código stratified agrupa por group, exige identificadores únicos y quotas para todos estratos, usa seed derivada por grupo. Dos de a y dos de b, cuota 1 cada: una unidad por grupo. Si falta cuota de b, ValueError: evita silencio. No garantiza representatividad si marco inválido. En riesgos críticos preferir verificar todas las identidades privilegiadas autorizadas o especificar por qué no.

Ejemplo: 20 cuentas admin y 980 básicas, seleccionar 20 admin y 30 básicas. 2 fallas admin y 1 básica, tasa simple 3/50=6% no es estimador población (si básico aleatorio, ponderación 20/1000*2/20 + 980/1000*1/30, con incertidumbre; no transferir a población sin supuestos). Un fallo admin puede tener prioridad alta aunque sea minoritario.

## Práctica y referencias

Ejercicio: configurar cuotas y explicar por qué hay que informar muestra y población de cada estrato. Referencia 53A; estadística aplicada.

[Fuentes oficiales](referencia/fuentes.md).
