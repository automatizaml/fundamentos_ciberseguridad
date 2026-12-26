# 12. Evidencia suficiente, pertinente y confiable

[Índice](README.md)

**Objetivo: separar registro disponible de evidencia admisible.**

## Desarrollo

Una evidencia debe referirse al criterio, activo, tenant, versión y periodo. Pertinencia: responde pregunta; suficiencia: conjunto cubre condición; confiabilidad: procedencia y método verificables; actualidad: compatible con versión/punto de evaluación. Una captura sin fecha o fuente no permite concluir. Un hash permite contrastar bytes, no garantiza autenticidad. Preservar referencia y cadena de custodia cuando procede (M27).

Función admissible compara scope (tenant, asset, criterion, environment), método, ref, integridad declarada, versión y edad. Estado ADMISSIBLE es resultado del modelo, no firma real. Si timestamp futuro, FUTURE; viejo, STALE; ámbito equivocado, WRONG_SCOPE. Límite de edad 7 días en ejemplo, no universal: un diseño puede conservar validez más tiempo, mientras datos operativos cambian rápidamente. Debe fijarse antes, y cambio de versión invalida reuso.

Ejemplo: prueba JWT revocación realizada en v1 antes de actualización; criterio v2 no puede usarla como aprobación actual. Pedir retest y registrar falta. 

## Práctica y referencias

Ejercicio: cambia versión y fecha en fixture; justifica discrepancia. Referencias 53A, M27.

[Fuentes oficiales](referencia/fuentes.md).
