# 16.13 — Auditoría de seguridad sin exposición innecesaria

[Índice](README.md) · [Laboratorio L](laboratorios/L-auditoria.md)

**Objetivo:** construir evidencia útil y acotada para decisiones y recuperación.

Registrar todo no equivale a observar bien. Un evento debe permitir responder qué ocurrió, qué principal, ámbito y operación estuvieron involucrados, cuál fue el resultado y qué revisión o versión de objeto se observaba. Para datos confidenciales, la misma traza puede constituir exposición si guarda documentos, tokens, secretos o datos de personas. El laboratorio usa identificadores sintéticos y no contiene ninguno de esos valores reales.

El esquema de auditoria.py contiene exactamente correlacion, actor, tenant, accion, resultado y version. Se valida al crear y al serializar. Identificadores siguen formato limitado; acción y resultado pertenecen a enumeraciones. El campo version es cero para denegaciones en que no debe registrarse una versión del recurso. No se guarda el título. Un correlativo de aula C-1 no es un identificador global ni una prueba temporal; la aplicación asigna uno por intento de registro. Las pruebas comparan los valores esperados, no solo la existencia de una fila.

## Correlar sin confundir

Una auditoría operativa suele añadir fecha UTC, zona si se requiere, identidad de origen, revisión de artefacto, contexto de solicitud y correlación distribuida. Una fecha en UTC es útil para ordenar entre sistemas, pero no prueba por sí sola sincronización ni autenticidad. Un identificador estable de correlación no debe divulgar credenciales. El esquema reducido del aula no implementa reloj ni integridad externa del log.

La serialización JSON estructurada ayuda a delimitar campos y evita construir líneas por concatenación con datos sin validar. No garantiza que un consumidor posterior interprete bien todos los campos; debe aplicar su propio esquema y controles de acceso. El caso de entrada inválida o identidad desconocida en Portal devuelve un error sin evento de esa tabla; está fuera del esquema de actores conocidos. Esto es una limitación explícita: un sistema completo necesita estrategia de registro de incidentes de autenticación y entradas inválidas, con redacción y control de recursos.

## Relación con la transacción

Si la transición y el log de éxito se confirman juntos, no se deja evidencia de éxito para una transición revertida. No se almacena un evento de error en la misma transacción que se revierte; se requeriría un canal externo de observabilidad para diagnósticos. El registro de denegación de un actor conocido se confirma sin cambios documentales. Falta implementar retención, integridad externa, alertas, control de lectura, separación de responsabilidades y acceso a logs.

**Ejercicio:** analiza la serialización de una denegación. Intenta añadir un campo de título ficticio al objeto de evento y comprueba que se rechaza. Describe qué evento mínimo adicional usarías para una falla de sistema sin registrar el cuerpo de una solicitud.

Referencias: R264, R255, R267.
