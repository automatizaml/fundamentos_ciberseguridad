# Informe de ejemplo para comité de riesgo (caso ficticio)

**Corte de caso:** 26-12-2026. **Decisión solicitada:** mantener HOLD en criterios críticos y autorizar preparación de tratamiento/validación, no salida a producción. Datos de aula; no son evaluación ni cifras de AutomatizaML, Indoor/Barca u otros sistemas.

| Indicador | Observado en modelo | Lectura |
|---|---:|---|
| ALE teórica anual | CLP 5,4 M | supuesto Poisson/triangular |
| media MC | CLP 5,34 M | 20.000 años virtuales |
| VaR95 | CLP 20,71 M | percentil, no máximo |
| ES95 | CLP 26,90 M | promedio cola superior |
| P(L>20 M) | 5,445% | límite aula 5%, Wilson MC 5,139–5,768% |
| reducción ALE objetivo | CLP 3,132 M/año | hipótesis no verificada |
| ruta crítica ideal | 3,5 h | no incluye limitación operador |
| cola 400 a 120/h con llegada 100/h | 20 h | no cumple recuperación rápida |
| cobertura ejercicio simulado | 2/5 =40% | uno PASS, uno FAIL, tres no concluyentes |
| proveedor | score .925 observado; 2/3 cobertura de peso | requisito crítico UNKNOWN |
| SoA local | 4 incluidos no probados, 1 exclusión no justificada | incompleta |

## Decisiones y recursos

1. Mantener prohibición de habilitar operaciones con accesos cruzados no comprobados. Dueño de app prepara matriz completa y prueba negativa en staging propio autorizado.
2. Diseñar restore consistente y medir capacidad/backlog con carga representativa. Dueño de servicio define alcance y BIA; TI prepara ensayo seguro. No deducir retorno de SQLite local.
3. Solicitar evidencia del proveedor sobre responsabilidades y continuidad, definir salida. Revisar con rol competente antes de contratar.
4. Confirmar parámetros del modelo (frecuencia, pérdidas, costos, dependencias, efectividad); considerar alternativas dentro de restricciones. No asignar presupuesto real a partir de números hipotéticos.
5. Completar exclusión SoA con referencia autorizada y evidencia; realizar auditoría/revisión formal si corresponde.

Cierre esperado: cada acción tiene dueño, fecha y prueba, y la dirección decide sobre riesgo residual; no se da por hecho. Resultados reproducibles en [integrador](../fixtures/integrador-resultado.json). Estadísticos no validan parámetros. No certificación ni valoración real.
