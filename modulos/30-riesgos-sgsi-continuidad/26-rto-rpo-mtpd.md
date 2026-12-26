# 26 · RTO, RPO, MTPD/MAD, MBCO y ventanas de decisión

**Competencia:** especificar objetivos operacionales, medirlos con el mismo origen temporal y entender diferencias.

RTO (objetivo de tiempo de recuperación) es cuánto tiempo se pretende tardar en recuperar una actividad o sistema al nivel definido. RPO (objetivo de punto de recuperación) es cuánto retroceso temporal de datos se admite respecto del evento. MTPD (período máximo tolerable de interrupción, también denominado MTD/MAD en distintas guías) representa el límite más allá del cual impactos resultan inaceptables, según definiciones adoptadas. MBCO (objetivo mínimo de continuidad) especifica nivel de capacidad requerido durante disrupción. No son medidas tecnológicas universales; define exactamente alcance y evento de inicio.

## Línea temporal

~~~mermaid
flowchart LR
 A[Último punto consistente 09:50] --> B[Falla 10:00]
 B --> C[Detección 10:10]
 C --> D[Declaración 10:30]
 D --> E[Restore técnico 11:40]
 E --> F[Validación negocio 12:20]
 F --> G[Servicio mínimo 12:30]
~~~

Caso de aula RTO 3 h desde falla, RPO 15 min. Punto consistente 09:50 ⇒ pérdida temporal 10 min. Servicio mínimo 12:30 ⇒ 2,5 h, pasa RTO y RPO si se cumplieron criterios de datos y capacidad. Si solo se reporta 70 min desde declaración a restore, se ocultan detección, declaración y validación. Define cuándo se considera servicio mínimo (por ejemplo, transacción de negocio validada, evidencia íntegra y solo accesos autorizados).

Un RPO de 15 min no implica que se perdieron quince minutos de información: puede perderse 0 si no hubo actividad; o una transacción crítica en diez minutos que obliga a reconciliar. Para múltiples sistemas, punto consistente común es más importante que el más reciente individual. Si DB 09:55 y objetos 09:10 no se pueden reconciliar, RPO no demostrado.

## Presupuesto temporal

Si máximo tolerable 6 h, RTO objetivo 4 h y se necesita 1,5 h para liquidar backlog, queda 0,5 h de margen, asumiendo que no existan otros límites. Un RTO igual al MTPD deja sin espacio para actividades posteriores. Si MBCO es 60% del rendimiento normal pero demanda durante cierre es 120%, backlog aumenta; capacidad mínima no basta indefinidamente. Calcula tiempo para retomar, comparar alternativas y activar continuidad antes de agotar margen.

## Práctica

[objetivos](laboratorios/L22-objetivos.md): evalúa casos de restauración técnica rápida pero validación tardía; exige timestamp consistente y capacidad. Cambia punto de recuperación a 09:30 y observa FAIL por RPO. Incluye un caso UNKNOWN por ausencia de evidencia. Ver [NIST SP 800-34](referencia/fuentes.md#r923). No asignes objetivos reales sin BIA y acuerdo del negocio.
