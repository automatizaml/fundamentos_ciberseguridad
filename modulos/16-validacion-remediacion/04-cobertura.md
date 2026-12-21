# 16.04 — Cobertura, denominadores y falsos pases

[Índice](README.md) · [Laboratorio C](laboratorios/C-cobertura.md)

**Objetivo:** medir comprobaciones ejecutadas, resultados y ausencias sin inflar la confianza.

Sean P los casos planificados únicos, E los que realmente se ejecutaron con observación concluyente, A los que pasan, F los que fallan, B los bloqueados y N los que no se ejecutaron. En el modelo todos los conjuntos son disjuntos y P=A+F+B+N, E=A+F. Definimos:

- cobertura de ejecución = E/P;
- tasa de aprobación sobre ejecutados = A/E;
- tasa de aprobación sobre el plan = A/P.

Un plan vacío no implica 100% de cobertura; las razones con denominador cero son indefinidas y se representan por None. Si P=5, A=2, F=1, B=1 y N=1: cobertura 3/5=60%, aprobados sobre ejecutados 2/3≈66.7%, sobre plan 2/5=40%. Declarar 66.7% de cobertura confunde dos indicadores.

El universo debe fijarse con identificadores antes de ejecutar. El programa rechaza casos inesperados y duplicados para impedir que repetir una prueba fácil aumente artificialmente el denominador o el numerador. Una ejecución nueva reemplaza el dictamen del caso en un corte documentado; no elimina automáticamente evidencia previa. Para series temporales conservar versión del plan y fecha de corte.

## Matriz y combinatoria

El portal tiene cinco identidades de aula, cuatro estados y cuatro acciones. La matriz de política evalúa 5×4×4=80 celdas; el oráculo independiente enumera acciones esperadas por identidad y estado. Cubre ese dominio, no cadenas arbitrarias, todas las identidades posibles ni todos los estados del sistema. La aplicación añade una secuencia de 12 casos de integración. Un test de matriz puede registrar 80 subpruebas bajo un solo método de unittest; no deben confundirse métodos, subpruebas y casos de integración.

Para crecer, distingue cobertura de requisito, de combinaciones y estructural. Ejecutar todas las ramas de un método no demuestra que las aserciones comprueben las propiedades correctas. Un conjunto de casos designados con riesgo puede priorizar fronteras, rol desactivado, pertenencia a tenant, estado y versión. Si existe redundancia, diseñar particiones de equivalencia y justificar qué combinación se omite. Muestreo no equivale a prueba exhaustiva.

## Riesgo de agregación

Una media de 99% puede esconder una falla en un requisito de separación de tenants. Una compuerta debe impedir liberación si falla cualquier requisito crítico, aunque aprueben el resto. Distingue "sin falla observada" de "comprobado en el ámbito definido". No comparar porcentajes entre cortes con planes distintos sin reconciliar el denominador.

**Ejercicio:** agrega un requisito de auditoría bloqueado al plan de ejemplo. Calcula los tres indicadores y explica cuál cambia. Propón una tabla de seguimiento con universo fijo y motivos de bloqueo específicos.

Referencias: R255, R256, R260; módulo 15.19.
