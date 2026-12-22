# Lección 01 — Monitorización, observabilidad, auditoría y detección: cuatro problemas distintos

[Índice](README.md) · [Siguiente](02-arquitectura.md)

## Desarrollo técnico

Una máquina puede estar disponible y, simultáneamente, autorizar mal documentos. Un error de aplicación puede usar respuestas 200 y latencia normal. No se deduce seguridad de que CPU y RAM estén verdes. Monitorear es observar variables e identificar condiciones conocidas; observabilidad permite investigar estados internos a partir de señales; auditoría reconstruye quién hizo qué, dónde, cuándo y con qué resultado; detección transforma evidencia imperfecta en hipótesis accionables. Un SIEM no vuelve seguro un sistema: junta, normaliza y analiza evidencia sujeta a pérdida, error y abuso.

| Pregunta | Señal primaria | Límite |
|---|---|---|
| ¿Está sano el servicio? | SLI, métricas y sonda | 200 no prueba autorización |
| ¿Qué operación falló? | Log estructurado | mensaje puede faltar o mentir |
| ¿Dónde se consumió tiempo? | Traza de spans | muestreo y relojes limitan |
| ¿Quién cambió rol? | Auditoría de autoridad | proteger independientemente |
| ¿Es incidente? | Regla + contexto + revisión | un match no demuestra intención |

Diseña una cadena desde evento hasta respuesta. Fuente y ruta de entrega son activos. El monitor no debe poseer autoridad innecesaria para cambiar apps, secretos ni archivos. Un registro de auditoría de acción crítica no puede depender sólo de que el proceso observado decida emitirlo. Separar plano de administración, evidencia, tratamiento y retención. Caso Firmatraza: denegaciones por tenant, proxy mide latencia, DB audita cambios de roles, logs preservan eventos sin documentos. Si todos muestran normalidad pero sonda del pipeline desaparece, hipótesis de falta de telemetría, no ausencia de amenaza. Distinguir OK, ERROR, NO_DATA y NO_OBSERVADO. Gate no valida servidores reales.

## Práctica y evidencia

- [Laboratorio 32: gate](laboratorios/32-gate.md) · [Código](codigo/gate.py)
- [Laboratorio 02: evento](laboratorios/02-evento.md) · [Código](codigo/evento.py)
- [Laboratorio 28: calidad](laboratorios/28-calidad.md) · [Código](codigo/calidad.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R692, R693, R694, R695 en el [catálogo de fuentes](../../docs/referencias.md).
