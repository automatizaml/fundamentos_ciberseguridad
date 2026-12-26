# 25 · Business Impact Analysis (BIA): comprender qué debe continuar

**Competencia:** derivar prioridades y necesidades de continuidad desde las consecuencias de interrumpir procesos, no desde la potencia del servidor.

Un BIA estudia cómo evoluciona el impacto si una actividad no puede producir los resultados requeridos. Se diferencia de evaluación de riesgo: el BIA pregunta «si esta actividad se interrumpe, ¿qué ocurre y cuándo resulta intolerable?», sin necesitar conocer frecuencia de la causa. La evaluación de riesgo pregunta además «qué puede causarlo, con qué frecuencia y qué tratamientos son apropiados». Ambos se alimentan: BIA proporciona magnitud temporal; análisis de riesgos considera escenarios y frecuencia. NIST IR 8286D extiende la mirada de BIA al impacto sobre objetivos, también confidencialidad e integridad.

## Procesos versus aplicaciones

En nómina, el proceso incluye novedades, cálculo, validación, autorización, generación de transferencias y conciliación. «Softland disponible» no prueba que todos los pasos funcionen. En firma, se incluye carga, asociación de destinatarios, autenticación, consentimiento, sello de evidencia, notificación y descarga; el servicio mínimo puede estar restringido a documentos previamente preparados. En RAG, la búsqueda puede ser secundaria para ciertas operaciones; para otras puede ser asistencia esencial. Pregunta a dueño del proceso cuál es su resultado mínimo aceptable.

## Entrevistar y construir curva de impacto

1. Identifica entregable, usuarios, calendario, volúmenes y fecha límite.
2. Define qué significa interrupción: total, parcial, degradación o pérdida de integridad.
3. Estima impacto acumulado a 15 min, 1 h, 4 h, 1 día, 3 días, etc.; adapta intervalos al proceso.
4. Incluye operación alternativa, recursos necesarios, datos y dependencias.
5. Determina umbrales no tolerables y objetivos negociados de recuperación.
6. Valida resultado con negocio y TI; documenta incertidumbre y diferencias por temporada.

| Tiempo | Firma documental (aula) | Nómina en cierre (aula) |
|---|---|---|
| 30 min | cola manejable | posible reintento |
| 2 h | validación de alternativa | comienza a consumir margen |
| 4 h | necesidad de capacidad mínima | riesgo de no finalizar |
| 8 h | posible compromiso contractual | objetivo de pago en riesgo |
| 24 h | posible pérdida de cliente | impacto grave |

Las consecuencias de aula son relativas, no conclusiones sobre sistemas reales. No asignes automáticamente impacto por hora multiplicando facturación; algunas transacciones se recuperan después y algunas fechas tienen discontinuidades. Modela curva por tramos y umbrales no monetarios.

## Salida del BIA

Matriz de procesos cap. 27, dependencia crítica, recursos mínimos, tiempo máximo tolerable, RTO/RPO, capacidad mínima, backlog y ventanas críticas. El BIA debe ser revisado cuando cambie volumen o proceso, no solo un PDF de auditoría.

**Práctica:** completa [BIA](plantillas/08-bia.csv) y [curva](laboratorios/L21-curva-bia.md) con datos ficticios; compara actividad normal y cierre. Haz que las estimaciones provengan del dueño hipotético, no del administrador de base. Lectura [NIST IR 8286D](referencia/fuentes.md#r922), [ISO 22301](referencia/fuentes.md#r914).
