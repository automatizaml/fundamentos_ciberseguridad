# 35 · BIA, objetivos de recuperación y prueba funcional

BIA identifica procesos, impactos temporales, dependencias y prioridades. Para firma documental, falta de disponibilidad impide revisar/entregar; para nómina, ventana de pago puede ser crítica; para RAG, quizás alternativa manual aceptable. Clasificar por caso y contrato. MTPD es tolerancia máxima a interrupción según impacto; RTO tiempo objetivo de recuperación, RPO pérdida de datos tolerada en tiempo. RTO de DB no es RTO del proceso.

Fixture: interrupción 10:00, servicio funcional verificado 10:15, último checkpoint consistente 09:57. RTO observado de escenario = 15 min, RPO = 3 min; objetivos 20 y 5. Si prueba funcional falla, HOLD aunque ambas cifras estén bajo umbral. Si timestamps carecen zona, rechazar. No usar horas del host como fecha legal.

Organizar recuperación por grafo: red/acceso, identidad/llaves, base, documentos, API, índices, monitor, entrega y aprobación. Controles de privacidad y seguridad van antes de abrir, no después. Evaluar backlog: capacidad de procesamiento debe superar tasa de llegada para drenar. Si llegan 100/h y se procesan 120/h, cola 400 se drena 20h, no 3,3h (400/120 ignora llegada). Consultar módulo 30 y plan de continuidad.
