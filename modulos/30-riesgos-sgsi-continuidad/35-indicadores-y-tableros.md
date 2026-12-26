# 35 · KRI, KPI, KCI, métricas, semáforos y comunicación de incertidumbre

**Competencia:** diseñar indicadores con numerador, denominador, cobertura, ventana, dirección, umbral y responsable.

KRI (indicador clave de riesgo) informa exposición o proximidad a tolerancia; KPI desempeño de proceso; KCI eficacia/operación del control. Las categorías no son exclusivas. Ejemplo: éxito de backup es resultado del trabajo; máximo tiempo desde punto recuperable medido es exposición; proporción de pruebas de restore concluyentes aprobadas informa control. No medir únicamente facilidad de extracción. Una métrica buena sirve para una decisión específica.

| Indicador | Fórmula/ventana | Umbral ficticio | Limitación |
|---|---|---|---|
| RPO observado | evento−punto consistente, minutos/ensayo | ≤15 | solo ensayos cubiertos |
| accesos críticos revisados | revisados/población activa en corte | 100% | inventario debe reconciliarse |
| acciones críticas vencidas | cantidad al cierre | 0 | dueños y fechas verificados |
| cobertura pruebas | concluyentes/aplicables | ≥95% | no implica aprobar |
| excedencia proyectada | años simulados L>límite / n | ≤5% | modelo, SE, supuestos |

Un 99% de alertas resueltas puede ocultar una alerta crítica pendiente; presenta cola por categoría. Si denominador es cero, no es 100%; es NA si población realmente vacía y política así lo define, UNKNOWN si falta evidencia. Si 8 de 10 casos concluyentes aprueban pero 90 no ejecutados, aprobación concluyente 80%, aprobación sobre aplicables 8%, cobertura 10%; las tres cifras responden preguntas diferentes.

## Umbrales, envejecimiento y tendencias

Define unidades, inclusividad y cadencia. Verde no equivale a ausencia de riesgo. Un KRI trimestral sin datos nuevos no debe mantenerse verde perpetuamente; añade fecha máxima de frescura, UNKNOWN para atrasos y escalamiento explícito. Para series ruidosas, puedes usar ventana móvil y reglas de persistencia, pero no demores respuesta a fallas críticas. Evita promediar porcentajes de poblaciones distintas: si tenant A 1/1 y B 50/100, total 51/101≈50,5%, no promedio 75%; ambos pueden reportarse según objetivo y no ocultar tenant afectado.

## Tablero ejecutivo

Presenta escenarios fuera de apetito, decisiones requeridas, tendencias con cobertura, acciones vencidas, ensayos y cambios materiales, no solo «score 87%». Acompaña cifras probabilísticas de intervalos y fecha. Identifica señales de cambio con denominador y fuente. Define dueño de métrica y de respuesta.

**Práctica:** [KRI](laboratorios/L28-kri.md) y [cobertura](laboratorios/L29-cobertura.md). Usa [diccionario](plantillas/13-kri.csv) para construir semáforos incluyendo UNKNOWN, caso de denominador cero y fecha vencida. El dashboard jamás sustituye revisión de riesgos.
