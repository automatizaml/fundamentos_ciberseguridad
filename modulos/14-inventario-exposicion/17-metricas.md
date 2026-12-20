# 17. Métricas de inventario y exposición: un tablero defendible

## Objetivos

Calcular cobertura fresca, estado conocido/faltante y responsables; conservar población y fecha de corte; diseñar indicadores que no confundan inventario con seguridad.

## 1. Denominador explícito y población

Un inventario de 50 recursos no dice si cubre todos. Define universo autorizado U con fuente y revisión: activos registrados en cuentas/ámbitos incluidos, conciliados con procesos de alta/baja. Para atributos f, cada activo debe clasificarse vigente, vencido, desconocido/conflicto según método. Cobertura fresca = # activos con observación vigente y evidencia / # universo de activos aplicables. Numerador no es aprobación de control. Sin universo conocido no se calcula porcentaje total, se declara cobertura parcial/indeterminada. Si U vacío, N/D, no 100%. Comparar por grupo (ambiente, servicio crítico, región, proveedor, familia, tipo) y no esconder estrato crítico detrás de media.

[metricas.py](codigo/metricas.py) recibe IDs del universo sin duplicados, fichas, corte UTC y edad máxima. Valida fichas ajenas, fechas futuras, clasifica sin evidencia/fecha como desconocida, vencida cuando edad > umbral. Cuenta sin dueño incluso si ficha ausente. El modelo no implementa conflictos: esos casos se resuelven previamente mediante lección 03 o se contabilizan como desconocidos. No mide veracidad de evidencia. Se trata cada ID con una ficha para perfil, no todos atributos simultáneamente.

## 2. Ejemplo

U={A1,A2,A3}. A1 evidencia hoy y dueño, A2 evidencia hace 8 días con dueño, A3 sin ficha. Política edad<=7 días. Resultado:

| Estado | Cantidad | Fracción |
|---|---:|---:|
| Vigente | 1 | 1/3 |
| Vencida | 1 | 1/3 |
| Desconocida | 1 | 1/3 |
| Sin dueño | 1 | 1/3 |

Cobertura fresca 33,33%; no decir «33,33% seguro». La cobertura de dueño es 2/3. Si A3 se elimina del denominador sin evidencia de retiro, métricas mejoran artificialmente. Registrar cambios de universo por período y calcular cohortes comparables. Si activos críticos son A2/A3, cobertura fresca crítica 0%, riesgo de información requiere acción, no evidencia de explotación.

## 3. Indicadores con significado

| Indicador | Numerador/denominador | Decisión |
|---|---|---|
| Cobertura fresca | activos vigentes/aplicables | completar evidencia según criticidad |
| Dueño identificado | activos con dueños/aplicables | resolver responsabilidades |
| Inventario de software con versión | componentes conocidos con versión/componentes listados | mejorar identificación, no inferir completitud |
| Desviaciones de perfil | casos observados fuera de baseline/casos concluyentes | abrir revisión, no contar desconocidos como aprobados |
| Exposición por zona | endpoints con alcance modelado P/casos documentados | contrastar política aprobada, no ranking de objetivos |
| Cobertura IPv6 | casos IPv6 concluyentes/aplicables IPv6 | corregir brechas de evaluación |
| Excepciones vencidas | excepciones vencidas/registradas al corte | revisar riesgo con dueño |
| Deriva corregida | cambios confirmados con retest/cambios asignados | seguimiento de proceso |

Si un endpoint público está aprobado, no necesariamente hallazgo. «Cantidad de puertos» mezcla protocolos, instancias, proxies, dependencia y roles; no es score universal. No multiplicar puertos por criticidad sin explicación. Una arquitectura puede reducir publicaciones directas pero aumentar dependencia de proxy, no concluye seguridad superior sin revisar controles y disponibilidad. Mantener datos de inventario privados, solo agregados no sensibles en informe público.

## 4. Frecuencia y automatización

Inventario de runtime puede cambiar en segundos; ajuste frecuencia dependiente de riesgo y costos. Control de identidad y versiones requiere sincronización al cambio, no necesariamente consulta masiva repetida. En arquitectura productiva, agentes/exportadores autorizados generan metadata acotada y eventos de cambios; reconciliar con fuente administrativa. No diseñamos recolectores masivos ni hacemos consultas externas. La automatización debería validar esquema, identidad, fuente, permiso, timestamp y cobertura antes de ingestión. Rechazar datos inesperados, proteger secretos, no lanzar sondeos al ver ausencias. Quien aprueba remediación es responsable, no un contador.

## 5. Tablero de gestión

Presentar junto con cifras: corte, universo, versión de definición, activos excluidos, desconocidos, distribución por estrato y acciones. Un gráfico de tendencia puede mostrar cobertura fresca con línea de referencia, indicando alta/baja de universo si cambia. Dos series diferentes no se deben promediar: cobertura de activos y tasa de pruebas de controles (módulo 13). Mostrar el ticket de investigación cuando falla dato y fecha de siguiente revisión, no inventar información.

**Práctica:** [Laboratorio P](laboratorios/P-metricas.md). Cambia corte y universo de aula justificando modificación; calcula cobertura y vencimiento de excepción. **Fuentes:** R206–R208, R193, módulo 13. [Siguiente](18-integracion.md).
