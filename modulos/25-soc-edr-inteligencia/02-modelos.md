# Lección 02 — Diseño SOC interno, compartido, MSSP/MDR y operación gradual

[Índice](README.md) · [Anterior](01-soc.md) · [Siguiente](03-roles.md)

## Desarrollo técnico

Un SOC interno controla prioridades, datos y decisiones, pero necesita personas, conocimiento, turnos y mantenimiento. Un MSSP opera servicios contratados (p.ej. alertamiento o administración), MDR suele aportar detección/investigación/respuesta gestionada según contrato. No asumir que proveedor externo tiene autorización para aislar máquinas, leer documentos o actuar 24/7. Precisar alcance, fuente, datos/residencia, disponibilidad, tiempos, escalamiento, obligaciones de notificación, quién contiene y quién restaura, exportabilidad de evidencia y salida del contrato. Distinguir servicios por entregables verificables, no por acrónimo.

Modelo de tres niveles: básico: inventario, logs críticos y dueño, teléfono de emergencia, acceso mínimo y copia de evidencia separada. Intermedio: instrumentación y reglas, endpoint sensor en flota soportada, EDR/SIEM o servicio gestionado evaluado, turnos y tickets. Avanzado: correlación multifuente, inteligencia con feedback, automatizaciones acotadas y pruebas continuas. El crecimiento debe responder a necesidades; un SOC con 100 reglas sin analistas tiene mayor backlog. Si llegan 12 casos/hora y capacidad 8, después de 5h se agregan 20 pendientes (sin considerar picos). backlog.py modela esa conservación. Guarda también antigüedad y criticidad, no sólo cantidad. Dimensiona por episodios e impacto, no EPS.

Para AutomatizaML, un alcance ficticio incluye infraestructura propia Ubuntu/Docker, cloud e identidad, no equipos de clientes sin contrato. Firmatraza exige evidencia de decisión y separación tenant; Deepquery, auditoría de herramientas y datos; Odoo, continuidad y datos laborales. Diseña tabla de soporte por servicio/horario/dueño/alterno. No usar información de negocio en alertas innecesarias. El rol jurídico y titular de datos evalúan obligaciones específicas; no se emite conclusión legal.

## Práctica y evidencia

- [Laboratorio 01: backlog](laboratorios/01-backlog.md) · [Código](codigo/backlog.py)
- [Laboratorio 05: sla](laboratorios/05-sla.md) · [Código](codigo/sla.py)
- [Laboratorio 06: cobertura](laboratorios/06-cobertura.md) · [Código](codigo/cobertura.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R759, R757, R785 en el [catálogo de fuentes](../../docs/referencias.md).
