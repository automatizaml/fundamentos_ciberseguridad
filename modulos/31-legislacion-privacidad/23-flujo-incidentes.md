# 23 · Procedimiento de decisión y comunicación de incidentes

El equipo técnico descubre; la organización decide bajo plazos. Si el SOC espera autorización para siquiera registrar, se pierden horas. Si soporte anuncia causa y culpables sin evidencia, se agrava el daño.

```mermaid
flowchart TD
  A[Alerta y hora de conocimiento] --> B[Contener y preservar evidencia]
  A --> C[Evaluar aplicabilidad y significancia]
  C --> D[Dueño ANCI y CSIRT si procede]
  C --> E[Dueño privacidad y cliente]
  B --> F[Investigar impacto y medidas]
  D --> G[Actualizar y cerrar]
  E --> G
  F --> G
```

Mantener en paralelo tres relojes: conocimiento de incidente, detección técnica y decisión de notificar. No trasladar artificialmente conocimiento al momento en que se reúne el comité. Tener suplentes y plantillas fuera del sistema afectado. La bitácora recoge lo sabido a cada instante, lo incierto y fuente; las correcciones se agregan sin reescribir pasado.

Para comunicación a cliente: hechos confirmados, alcance conocido y desconocido, medidas ejecutadas, atención/contacto y siguiente actualización. No prometer que no hubo fuga si no se sabe; no incluir detalle que permita acceso adicional, ni nombres o datos personales innecesarios. Para autoridad, usar canal y requisitos aplicables, no enviar correo de ejemplo del laboratorio.

Separar gestión técnica del análisis de fundamento de reporte; ambas se necesitan. Un ejercicio de mesa debe fallar deliberadamente una dependencia (proveedor indisponible, encargado enfermo, llamada fuera de horario) y medir tiempo real. Revisar [módulo 27](../27-respuesta-forense-restauracion/README.md).
