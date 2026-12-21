# 15.19 — Gobierno de cartera: métricas, cobertura y SLA

[Volver al módulo](README.md) · [Laboratorio P](laboratorios/P-metricas.md)

**Objetivos.** Construir métricas con denominador fijo y fecha de corte, representar vencidos e incertidumbre, y evitar sesgo de expedientes cerrados.

El tablero de vulnerabilidades debe responder preguntas de operación y gestión. Un número de hallazgos puede aumentar simplemente porque mejoró inventario o porque se integró una nueva fuente. Puede disminuir por desaparición de datos, cambio de filtro, reagrupación o retiro de activos, no necesariamente por reducción de riesgo. Separar flujo (aperturas, cierres, reaperturas del período) de stock (backlog al corte). Definir identidad de caso, universo, población de referencia y recuentos. Informar si cambian.

Una política de SLA para el aula usa fecha de apertura, fecha/plazo, corte, fecha de cierre con evidencia y excepción. El modelo considera vencida una fila abierta al alcanzar el plazo inclusivo para revisión (`corte >= plazo`), y a tiempo un cierre a más tardar el plazo (`cierre <= plazo`). Los dos criterios representan vencimiento de atención abierta y puntualidad de cierre; deben documentarse antes de comparar periodos. En política empresarial definir calendario hábil, timezone, horario, festivos y pausas aprobadas, y registrar diferencias de regla. Aquí se usa UTC y tiempos absolutos, no cálculo de jornada ni normativa.

| Indicador | Numerador / denominador | Límite |
|---|---|---|
| Cobertura de inventario | Casos esperados con ficha / universo | No prueba calidad de ficha |
| Backlog | Casos abiertos al corte | Casos sin ficha se muestran aparte |
| Vencidos | Abiertos con plazo alcanzado | No solo cerrados |
| Cierre en plazo | Cerrados con evidencia y fecha <= plazo / cerrados con evidencia | Sesgo de supervivencia |
| Excepciones vigentes | Abiertos con excepción posterior al corte | No elimina vencidos |
| Edad | Corte menos apertura para casos abiertos | No aplicar promedio sin percentiles |
| Tiempo de remediación | Cierre verificado menos apertura | Excluir, pero reportar, casos aún no cerrados |
| Calidad de evidencia | Casos con fuente, build y retest completos / universo | Definir evidencia mínima |

Nuestro ejemplo: universo de 4 IDs; 3 fichas; 1 sin ficha; 2 abiertos vencidos; 1 cierre con evidencia en plazo; 1 abierto tiene excepción vigente. El supuesto 100% de cumplimiento entre cerrados (1/1) coexiste con dos vencimientos y ficha faltante. Un ejecutivo que recibe solo "100% cumplimiento" podría tomar una decisión errada. Informar numeradores y denominadores, recuentos pendientes y su importancia, no esconder desconocidos como cero.

## Riesgo residual

Un caso aceptado temporalmente sigue siendo un caso abierto o estado explícito de riesgo residual. No se elimina del gráfico solo por aceptación. Si el objetivo es reducir casos críticos/vencidos, fijar denominador de activos cubiertos y revisar cambios de alcance. Para sensibilidad a tiempo, una distribución por edad (0–7, 8–30, >30 días en ejemplo) ayuda a descubrir cola de deuda. Para análisis de ETL de cartera, auditar duplicados de clave, fechas futuras, identidad incompleta y hallazgos sin propietario. Un cuadro por equipo puede dar incentivos de cerrar sin evidencia; retest documentado es control de calidad.

[metricas.py](codigo/metricas.py) valida universo, duplicados y fechas, solo cuenta cierre con evidencia, y conserva excepciones junto con vencidos. No implementa SLA contractual, eventos históricos ni tiempos de operación reales. Ejercicio P: presenta el ejemplo en una tabla con cuatro columnas: cobertura, stock abierto, vencidos y cierres a tiempo. Explica por qué 100% de cerrados a tiempo no representa el estado global. Establece alerta ante evidencia faltante y realiza revisión mensual de definiciones. Referencias R251, R252.
