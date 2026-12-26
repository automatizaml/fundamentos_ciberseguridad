# 08 · Identificación de escenarios: entrevistas, talleres y evidencia

**Competencia:** obtener escenarios accionables y acotar eventos sin usar catálogos como sustituto del conocimiento del negocio.

La identificación parte de «qué debe salir bien». Para un servicio de firma, un entregable debe quedar asociado al destinatario correcto y ser demostrable en el futuro. Pregunta cómo puede desviarse por error humano, fallo técnico, proveedor, operación deliberadamente maliciosa o evento físico. Usa diagramas de flujo y fronteras de confianza del módulo 17; reutiliza inventario y hallazgos del 29. No necesitas operar ataques para analizar escenarios.

Un taller exitoso incorpora dueño del proceso, TI, seguridad y personas que operan la tarea. El facilitador separa hecho, inferencia y supuesto. «Nunca pasó» no es evidencia de imposibilidad; «backup semanal» requiere identificar alcance, verificación y fecha. Si la incertidumbre es material, redacta una pregunta de evidencia en vez de inventar una precisión.

## Plantilla causal

| Campo | Ejemplo ficticio |
|---|---|
| Causa/condición | dependencia de una sola cuenta administrativa |
| Evento | pérdida temporal de acceso autorizado a administración |
| Activo/proceso | infraestructura documental y soporte |
| Consecuencia | demora en recuperar el servicio después de un fallo |
| Horizonte/unidad | año, eventos de pérdida de acceso |
| Controles actuales | procedimiento de emergencia, suplencia |
| Evidencia | ensayo fechado, registros de autorización |
| Incertidumbre | falta de ensayo fuera de horario |
| Dueño | encargado de servicio |

Se deben delimitar eventos para que no haya doble conteo. «Falla proveedor» y «indisponibilidad de firma por la misma falla» pueden ser un solo escenario con efectos múltiples. No incluyas un escenario por cada control ausente si todos conducen al mismo evento.

## Técnicas complementarias

- Taller por proceso: descubre consecuencias y dependencia humana.
- DFD y fronteras: descubre rutas de datos y autoridad.
- Revisión de cambios/incidentes: descubre condiciones reales de operación.
- Árbol de fallos: examina condiciones necesarias/suficientes.
- Checklist: controla omisiones, no prueba completitud.
- Entrevista a proveedor: explicita responsabilidades, continuidad y salida.

Cada técnica tiene sesgo. Un taller puede excluir turnos nocturnos; logs no capturan lo que no se instrumentó; una auditoría muestreada no cubre toda la población. Mantén una columna de fuente y fecha.

**Práctica:** redacta cinco escenarios, entre ellos error de permisos, inconsistencia de backup, caída de proveedor, falta de suplente y cambio de modelo IA. Separa evento y efecto con [registro](plantillas/04-riesgos.csv). Contrasta con [NIST IR 8286A](referencia/fuentes.md#r919).
