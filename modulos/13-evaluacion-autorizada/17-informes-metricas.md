# 17. Informes técnicos, comunicación ejecutiva y métricas

## Objetivos

Diseñar informes auditables, producir una exportación reproducible de datos sintéticos, calcular tasas con denominadores correctos y distinguir cobertura de cierre.

## 1. Dos audiencias, un mismo expediente

El informe ejecutivo responde: objetivo, alcance, limitaciones, exposición de negocio, decisiones y responsables. No necesita dumps ni comandos largos. El técnico responde: qué se probó, cómo, bajo qué criterio, build, prueba/evidencia, estado, impacto, causa, corrección, retest. Ambos deben conservar las mismas cifras y estado; no ocultar indeterminados en versión ejecutiva. Un anexo de hallazgos y evidencia permite trazabilidad sin exponer datos innecesarios.

Ejemplo ejecutivo: «Se examinaron 2 casos aplicables del fixture B1; 2 concluyentes, 1 desviación y 1 conforme. En B2 ambos pasan. La evaluación solo comprueba configuración de laboratorio, sin afirmar cumplimiento jurídico, seguridad de producción o cobertura de otros controles. H1 se cierra para B2 bajo retest acordado.» Esa redacción es más útil que «100% seguro». Declarar población, fecha, versiones, supuestos, riesgos residuales y no evaluados.

## 2. Esquemas de exportación

[reporte.py](codigo/reporte.py) genera JSON y CSV con campos fijos y orden de ID, validación estricta. Ambas representaciones contienen información equivalente. En CSV, abrir campos de fuente externa con un programa de hoja de cálculo puede interpretar fórmulas; aquí se restringen IDs a mayúsculas, dígitos y guiones/underscore con inicio letra y se limita prioridad/estado a enumeraciones. No es sanitizador genérico de CSV, no usarlo con texto libre ni datos reales. Una producción real requiere codificación contextual, revisión de fórmulas, caracteres y control de acceso; una exportación es un tratamiento de datos.

La exportación usa saltos de línea fijos, csv.DictWriter y JSON ordenado. Si cambias formato, la equivalencia semántica puede persistir pero hashes no. El manifiesto protege bytes de la versión exportada. El informe no debería editarse manualmente para cambiar un estado; actualizar el registro de origen con historial y regenerar. La firma de informe puede autenticar un servicio, no sustituye revisión del revisor.

### Estructura de informe técnico

- Portada con evaluación ID, versión, fecha, clasificación y responsables.
- Objetivos, criterios y fuentes, patrimonio/alcance, exclusiones y dependencias.
- Diseño de muestreo y matriz de casos, métodos, fixtures y versiones.
- Resumen de conclusiones, indeterminados, bloqueados, pendientes y no aplicables.
- Hallazgos con evidencia mínima, causa y tratamiento, prioridad contextual.
- Retest, regresión, riesgos residuales y aceptación independiente.
- Referencias, anexos y manifiesto de evidencias autorizado.

La [plantilla de informe](plantillas/07-informe.md) propone esos campos. Evita métricas huérfanas, afirmaciones de conformidad no solicitadas y datos de configuración de producción.

## 3. Métricas de proceso

| Métrica | Fórmula | Precaución |
|---|---|---|
| Cobertura concluyente | (pasa+falla)/aplicables | excluye pendientes de numerador y no aplicables de denominador |
| Tasa de aprobación | pasa/(pasa+falla) | no inferir seguridad total |
| Abiertos vencidos | abiertos a corte con fecha límite anterior | congelar corte, incluir cartera abierta |
| Cumplimiento de cerrados | cierres a tiempo / cerrados a corte | sesgo de supervivencia: omite abiertos |
| Tiempo de remediación | cierre verificado - confirmación | incluir distribución y casos censurados |
| Reapertura | reabiertos / retests concluyentes del período | definir cohortes y no contar duplicados |
| Antigüedad | corte - fecha apertura | no confundir con impacto |
| Cobertura de estratos | concluyentes por estrato / aplicables por estrato | media global puede ocultar críticos |

Al calcular SLA, definir qué inicia reloj (confirmación, recepción o descubrimiento), si se cuenta calendario o días hábiles, pausa autorizada y zona horaria. Nuestro ejemplo usa tiempo de calendario, timestamp con zona y vencimiento explícito; no implementa días hábiles. Un ticket futuro no pertenece a corte pasado. Si cerrado después de corte, cuenta abierto en ese corte. Vence a las 14:00; a 14:00 exacto sigue dentro según convención del modelo, después está vencido. Un cierre a la hora exacta cumple.

[metricas.py](codigo/metricas.py) calcula abiertos, abiertos vencidos, cierres y cumplimiento de cerrados, indeterminado si denominador cero. Además calcula intervalo Wilson para proporciones Bernoulli (supuestos lección 07). No calcular estadísticas sobre duplicados de un mismo defecto como si fueran independientes. Si 4 de 5 cerrados a tiempo = 80%, pero hay 10 abiertos vencidos, reportar ambas métricas; una cifra aislada engaña. Una tasa de remediación alta puede reflejar que se cierran hallazgos simples mientras persisten críticos.

## 4. Ejemplo de tablero sintético

- 28 aplicables, 18 concluyentes, 10 sin conclusión: 64,3% cobertura.
- 14 pasan, 4 fallan: tasa de aprobación 77,8%.
- 3 hallazgos canónicos (4 fallos), 1 cerrado verificado, 2 abiertos; uno vencido.
- 1 retest inconcluso no se marca cerrado.
- 2 controles esenciales sin prueba: riesgo y siguiente acción explícitos.

No sumar estos porcentajes ni producir índice universal de seguridad. Mostrar corte temporal, tendencia con misma definición y versión, cobertura crítica y supuestos. Si se añadieron casos a mitad de período, comparar métricas con denominador y alcance adecuados. Separar confirmación de riesgo y aceptación de riesgo.

**Prácticas:** [Laboratorio O](laboratorios/O-metricas.md) y [Laboratorio P](laboratorios/P-reporte.md). Calcula valores al corte anterior/posterior; verifica igualdad JSON/CSV de los registros. [Siguiente](18-integracion.md).
