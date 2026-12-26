# 15 · Impacto económico: anatomía de una pérdida

**Competencia:** convertir un evento a consecuencias medibles sin doble conteo o monetización falsa.

Para modelar pérdida económica define la perspectiva: ¿empresa operadora, cliente, grupo consolidado o sociedad? Un pago contractual del operador al cliente puede ser pérdida de uno y transferencia al otro; consolidar ambos exige distinguir efectos. El horizonte importa (facturas hoy, costos diferidos, cancelaciones futuras). Usa CLP de fecha base para aula; no mezclar UF o USD sin regla de conversión y fecha. Monto de facturación mensual no equivale a lucro perdido.

## Componentes

| Componente | Método de estimación | Cuidado |
|---|---|---|
| costo respuesta | horas extraordinarias×costo incremental + asesoría | no duplicar costo de nómina fija |
| indisponibilidad | transacciones no recuperables×margen unitario | distinguir diferidas vs perdidas |
| recuperación | reposición, restore, validación | si incluido en respuesta no volver a sumar |
| obligaciones | montos aplicables bajo hipótesis contractual validada | no asumir multas sin base |
| clientes | churn incremental×margen futuro descontado | separar incertidumbre y evidencia |
| terceros | efectos a otros actores | no tratarlos automáticamente como costo propio |

Ejemplo: 8 h de falla, 120 documentos/h, 75% recuperables al volver el sistema, margen CLP 1.500 por transacción perdida. Pérdida de contribución = 8×120×0,25×1.500=CLP 360.000. Horas extra 24×18.000=432.000, proveedor extra 750.000. Total directo 1.542.000. Si se agrega penalidad hipotética CLP 500.000 en ese evento, total 2.042.000; debe ser aplicable y no duplicar monto ya contabilizado. Si el trabajo atrasado tiene costo de recuperación, añádelo como costo incremental, no como venta perdida.

No todos los daños son reducibles a dinero: divulgación de datos personales, integridad de evidencia y confianza pueden implicar obligaciones y consecuencias no negociables. Mantén dimensiones no monetarias, escalamiento y límites. Un escenario de exposición puede tener impacto en personas incluso si no genera pérdida directa inmediata.

## Impacto como distribución

La restauración puede tardar 1, 4 o 30 h; el impacto no crece siempre linealmente. Contratos o cierre contable crean saltos. Para tratar incertidumbre usa tres puntos con justificación: pérdida mínima plausible, moda (más probable, no mediana), máxima dentro del escenario, o cuantiles elicited. Una máxima de aula no constituye una cota real.

**Práctica:** [pérdidas](laboratorios/L07-perdidas.md): recalcula ejemplo con 90% recuperable, sin penalidad. Asegúrate de que no se incluye el documento recuperado como ingreso perdido. Luego modela dos eventos distintos (día normal y cierre) y explica por qué difieren.
