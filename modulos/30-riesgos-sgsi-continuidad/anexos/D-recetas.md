# D · Recetas de diagnóstico y revisión de decisiones

Cada receta parte de una observación; comprueba en fixture, revisa hipótesis y decide sin extrapolar. Vincular con [catálogo ejecutado](A-python-ejecutados.md), [tests](B-regresion.md) y [guía de implementación](J-implementacion-sgsi.md).

| Problema | Diagnóstico y acción | Referencia de aula |
|---|---|---|
| riesgo sin dueño | traza activo y escenario, asigna dueño competente; HOLD si crítico | L01 |
| activo sin escenario | revisar exposición y objetivos, no forzar riesgo sin base | L01 |
| score alto sin contexto | documentar objetivo, causa, evento, consecuencia | 02,12 |
| categorías incoherentes | validar monotonía y anclas antes de aplicar matriz | L02 |
| probabilidad faltante | UNKNOWN; solicitar evidencia; nunca P=0 por defecto | L02 |
| dos barreras comparten identidad | calcular causa común y revisar evidencia | L03 |
| tasa >1 | verificar eventos/año; convertir a P(al menos uno) | L04 |
| horizonte de EPSS distinto | no multiplicar por CVSS; separar indicadores | 12,13 |
| cero incidentes | revisar detección, exposición y límite superior | L05 |
| prior domina datos | comparar priors y comparabilidad ensayos | L06 |
| facturación perdida exagerada | separar transacción diferida y margen incremental | L07 |
| doble cuenta costos | alinear perspectiva y eliminar solapamientos | L07 |
| ALE sin unidades | CLP/evento × eventos/año; justificar independencia | L08 |
| máxima severidad tomada como anual | contar eventos; modelo compuesto | L10 |
| media usada como reserva | examinar VaR, ES, excedencia y capacidad | L11 |
| percentil discreto ambiguo | fijar inversa CDF y masa fraccional ES | L11 |
| exceso igual a límite | calcular P(L>umbral) estricta y frontera política | L11 |
| no aparece cola extrema | aumentar n, revisar soporte y escenarios omitidos | L12 |
| resultado varía semillas | cuantificar SE/intervalos; revisar versión RNG | L12 |
| ALE de cartera sumado con percentiles | simular dependencia, evitar suma de VaR | L13 |
| dos proveedores aparentemente distintos | verificar subproveedor/cuenta/factor común | L13,36 |
| tratamiento rentable solo en base | analizar rangos y estrés | L14 |
| parámetros inciertos | separar expectativa condicional de predictiva | L15 |
| eficacia 40+30=70% | verificar factores; efecto combinado bajo supuesto | L16 |
| costo de control subestimado | agregar recursos, mantenimiento, transición | L16 |
| opción económica incumple restricción | excluir antes de cartera | L17 |
| condición de cobertura de seguro desconocida | escalar revisión, no asumir pago | L18 |
| aceptación sin fecha | HOLD, autoridad y expiración | L19 |
| edición concurrente perdida | CAS y transacción atómica | L20 |
| acción cierra pero riesgo no probado | retest/recalcular residual | L33 |
| BIA basado en servidores | partir de proceso y entregable | L21 |
| impacto salta en cierre | curva por tramos y calendario | L21 |
| RTO desde declaración | medir desde origen acordado | L22 |
| punto DB reciente pero objetos antiguos | verificar punto lógico común | L26 |
| RPO temporal no captura transacción crítica | reconciliar operación y restricciones | L22,26 |
| dependencias circulares | bloquear DAG; diseñar bootstrap controlado | L23 |
| ruta crítica cambia | recalcular al modificar duración | L23 |
| paralelismo imposible | incluir recursos compartidos | L23 |
| backlog nunca limpia | comprobar μ≤λ y política de prioridad | L24 |
| RTO objetivo igual a MTPD | incluir validación, atraso y margen | L24 |
| réplica no cubre corrupción lógica | evaluar versiones históricas y restore | L25 |
| disponibilidad sin integridad | HOLD por prueba negativa faltante | L26 |
| backup success sin restore | ensayo representativo | L26, E |
| ejercicio tabletop presentado como prueba integral | distinguir nivel y cobertura | L27 |
| NA crítico indebidamente aprobado | justificación aparte; gate conservador | L27 |
| KPI 100% con población vacía | NA/UNKNOWN, no 100% | L28 |
| métrica antigua verde | frescura y estado UNKNOWN | L28 |
| 80% de pruebas concluyentes aprueban | reportar cobertura y aplicables separadas | L29 |
| proveedor score alto y requisito crítico desconocido | HOLD y solicitar evidencia | L30 |
| certificado proveedor sin alcance | verificar versión, servicios, período | 36 |
| SoA con exclusión sin fundamento | documentar comparación oficial y razón | L31 |
| control incluido no implementado | estado explícito y tratamiento | L31 |
| dos políticas vigentes | gestionar versión y aprobación | L32 |
| fecha de revisión vencida | escalar a dueño, no renovar automáticamente | L32 |
| cierre de hallazgo sin evidencia | rechazar cierre; retest | L33 |
| informe con puntaje global | presentar decisiones, riesgos y cobertura | M |
| auditor evaluó su propio cambio | declarar conflicto, revisión independiente | 04,43 |
| presión por certificar | verificar criterios y autoridad externa | 46 |
| pérdida de administrador | evaluar suplencia y plan seguro | 04,32 |
| cambio de modelo IA | reevaluar permisos, salida, datos, terceros | 42,48 |
| índice RAG anterior a ACL | mantener HOLD, reconciliar versiones | 48 |
| nómina fuera de ventana de cierre | activar BIA específico y reconciliar | 49 |
