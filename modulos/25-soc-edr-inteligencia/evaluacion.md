# Evaluación integradora — 100 puntos

[Índice](README.md). Escenario exclusivamente sintético: tres servicios documentales, analíticos y administrativos comparten infraestructura de aula, pero no comparten autorización. Una alerta aparece junto a retraso de ingesta y un indicador recibido por CTI. No se pide ejecutar una respuesta real. Antes de leer las soluciones, completa entregables, artefactos y pruebas.

| Parte | Tarea | Puntos |
|---|---|---:|
| A | Diseñar SOC gradual: RACI, ventanas, capacidad, cola y cobertura verificable | 15 |
| B | Investigar eventos de autorización y salud; construir expediente con hipótesis alternativas y línea temporal | 20 |
| C | Implementar y probar correlación que respete tenant, identidad, ventana, eventos repetidos y fuentes ausentes | 20 |
| D | Evaluar indicador, procedencia, vigencia, restricción de difusión y prioridad de vulnerabilidad | 15 |
| E | Proponer respuesta dry-run con aprobación, caducidad, dependencia y reversión; comprobar rechazo | 15 |
| F | Presentar métricas con denominadores, gate local/staging, evidencias y limitaciones | 15 |

Criterios: en cada parte, 40% justificación técnica, 40% evidencia reproducible, 20% interpretación, límites y documentación. Se recomienda 80/100 y ninguna falla crítica de aislamiento de tenants, privacidad, integridad o autorización. Si una falla crítica existe, corregir y repetir las pruebas, independientemente del puntaje. El resultado acredita aprendizaje de aula, no preparación para producción.

## Soluciones orientativas

- **A:** una persona responsable de triage y sustituto, escalamiento explícito y ventanas de servicio, sin afirmar 24/7. Usar [backlog](codigo/backlog.py), [sla](codigo/sla.py), [cobertura](codigo/cobertura.py). Medir volumen entrante, edad y capacidad disponible, y dejar zonas ciegas explícitas.
- **B:** distinguir hora del evento, recepción y consulta; separar una operación rechazada de un acceso consumado. Probar hipótesis de error de aplicación, abuso de autorización y pérdida de fuente. Preservar evidencia mínima con [evidencia](codigo/evidencia.py); el hash demuestra comparación de bytes, no identidad del recolector.
- **C:** [correlacion](codigo/correlacion.py), [agrupacion](codigo/agrupacion.py), [hunting](codigo/hunting.py). Dos eventos compatibles no prueban causalidad; demostrar también no correlación por tenant y por identidad incompatibles. Repetir con dataset controlado, anotar ausencia de fuente como desconocido.
- **D:** [indicadores](codigo/indicadores.py), [tlp](codigo/tlp.py), [cti](codigo/cti.py), [vuln](codigo/vuln.py). Validar tipo, vigencia, procedencia, permiso de difusión y relevancia local. KEV no demuestra explotación del activo; EPSS no es probabilidad de compromiso individual. Una coincidencia exige corroboración y no autoriza bloqueo.
- **E:** [decision](codigo/decision.py), [soar](codigo/soar.py), [acciones](codigo/acciones.py), [segmentacion](codigo/segmentacion.py). Requerir aprobador apropiado, ámbito del caso y versión de estado. Probar expiración, repetición, dependencia no resuelta; utilizar propuesta sin conector de ejecución.
- **F:** [medicion](codigo/medicion.py) y [gate](codigo/gate.py). Informar razón y población, casos sin etiqueta, percentiles y limitaciones. Mantener el gate pendiente por los ensayos de plataforma no realizados.

## Entrega y retroalimentación

Utilizar las [plantillas](plantillas/README.md), conservar salidas propias, reproducir regresión y seleccionar un taller del [anexo F](anexos/F-talleres.md). Explicar qué cambió respecto al fixture original y qué observación podría refutar la conclusión. Comparar con el modelo de solución sin confundir coincidencia con suficiencia de evidencia.
