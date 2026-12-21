# 15.17 — Política de priorización de correcciones por contexto

[Volver al módulo](README.md) · [Laboratorio N](laboratorios/N-prioridad.md)

**Objetivos.** Diseñar una decisión explicable, distinguir severidad y urgencia e impedir que datos faltantes degraden prioridad automáticamente.

Una empresa con cuatro servidores y un pequeño equipo no puede basarse solo en ordenar CVSS descendente. La pregunta de gestión es qué acciones deben ejecutarse primero dadas las restricciones y riesgos. La priorización requiere entradas transparentes, responsable, corte, política y capacidad. Antes de priorizar la corrección, resolver identidad y aplicabilidad o asignar tarea urgente de validación. No confundir validación con remediación ni autorizar cambios desde una clasificación.

Ejemplo: LAB-0001 tiene CVSS 6.1 y evidencia sintética KEV positiva, impacto medio y una ruta denegada. LAB-0002 tiene CVSS 9.8, EPSS sintético .02, impacto alto y alcance permitido. Ambos son P1 por motivos distintos. LAB-0003 carece de score y aplicabilidad conocida: validar. LAB-0004 tiene CVSS 1.6, impacto bajo, alcance denegado verificado, señal KEV negativa en conjunto completo y EPSS bajo: P3. La decisión sigue una política ficticia, no universal.

| Nivel | Regla de aula | Respuesta |
|---|---|---|
| VALIDAR | Identidad/aplicabilidad indeterminada o evidencia ausente | Resolver incertidumbre con plazo asignado |
| REVISAR_CIERRE | Estado no afectado o corregido | Sustentar y aprobar cierre/propuesta |
| P1 | Afectado y KEV sí; o impacto alto con alcance no denegado; o EPSS >=.2 y alcance no denegado | Coordinar decisión urgente y ventana segura |
| P2 | Afectado, no P1, impacto alto u otras condiciones de duda/alcance/control | Planificar breve plazo de revisión |
| P3 | Afectado con impacto bajo/medio, alcance denegado, control verificado y señales conocidas sin P1 | Mantenimiento planificado con seguimiento |

Los umbrales .2 y categorías P1–P3 son supuestos editoriales de aula para permitir reproducibilidad, no recomendaciones oficiales, requisitos legales ni SLA universales. Una empresa puede tener garantías contractuales y plazos diferentes. No se combinan por suma ponderada sin validar escala. No se usa un score local para decidir automáticamente tocar producción; el backend de la decisión entrega categoría, no ejecuta acciones.

## Decidir bajo incertidumbre y costo

Por seguridad, no interpretar None como False. Si EPSS no está disponible, una condición de bajo impacto con control verificado puede quedar P2 por falta de señal. Si el impacto es alto y alcance desconocido, P1 por política prudente. Una mitigación de red verificada puede reducir exposición del perfil observado, no elimina necesariamente la vulnerabilidad; no descendemos casos KEV positivos por ella. Debe valorarse continuidad y riesgo del cambio: ventana de mantención, dependencias, copias de seguridad probadas, compatibilidad y preparación de reversión. P1 significa preparar respuesta con urgencia, no aplicar actualización sin autorización.

Las prioridades de atención se pueden desacoplar de la prioridad de cierre: un caso VALIDAR de servicio crítico requiere respuesta rápida de dueño, no aparece en la cola de parches aún. Para operaciones reales, diseñar un SLA de validación además de remediación; también definir una ruta de incidente para signos de compromiso. Excepción temporal documenta responsable que acepta riesgo, medidas compensatorias, vencimiento y retest; no cambia la condición ni elimina vencimiento respecto del SLA de base. Evaluar sensibilidad: si cambian umbrales, ¿cuántos casos migran P1 a P2? ¿Existe evidencia de mejora posterior o solo reducción de backlog?

[prioridad.py](codigo/prioridad.py) es política de aula con entradas preanalizadas, no clasificador de ataques ni automatización de cambios. Ejercicio N: elimina KEV/EPSS en caso P3, cambia impacto y alcance, quita evidencia o cambia afectación. Documenta por qué cambió decisión y conserva fuentes. Referencias R246–R251.
