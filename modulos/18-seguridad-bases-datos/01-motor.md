# 18.01 — El motor relacional: del SQL al resultado

[Índice](README.md) · [Laboratorio A](laboratorios/A-motor.md) · [Código](codigo/motor.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio A.

## Qué debemos proteger

Una base no es un archivo con contraseña. Es un servicio que recibe instrucciones, transforma valores, decide permisos, coordina transacciones y conserva información incluso después de caídas. La confidencialidad exige distinguir al usuario de la aplicación del rol autenticado en el servidor de datos. Integridad exige que las modificaciones respeten claves, estado y concurrencia. Disponibilidad exige presupuesto, recuperación y observabilidad. Un mismo sistema puede cifrar discos correctamente y, sin embargo, entregar un documento de otra empresa debido a un predicado incorrecto.

En PostgreSQL, un proceso servidor atiende cada conexión (la arquitectura incluye otros procesos de fondo). El cliente envía mensajes del protocolo. SQL se analiza sintácticamente; el análisis semántico resuelve objetos, tipos y operaciones; la reescritura incorpora vistas y políticas; el planificador estima costos y el ejecutor realiza el plan bajo las reglas de visibilidad de la transacción. Esta división importa: los permisos y las políticas se aplican en el motor, no en el HTML. Un índice puede acelerar una consulta, pero no determina si el sujeto tiene derecho a leer la fila.

```mermaid
flowchart LR
 A[Actor autenticado por la aplicación] --> B[API y decisión de ámbito]
 B --> C[Driver y parámetros]
 C --> D[Análisis y reescritura SQL]
 D --> E[Planificador]
 E --> F[Ejecutor y snapshot]
 F --> G[(Tablas e índices)]
 F --> H[DTO mínimo]
```

## Parse, Bind, Execute

El protocolo extendido de PostgreSQL permite enviar el texto de la consulta y posteriormente valores. Parse crea una sentencia preparada con tipos explícitos o inferidos; Bind asocia argumentos y un portal; Execute ejecuta el portal, posiblemente en varias etapas de entrega de filas; Sync resuelve el ciclo del protocolo. Esto no obliga a que cada driver prepare una sentencia persistente por nombre; pueden existir preparaciones anónimas, cachés o composición cliente diferente. PREPARE SQL y el protocolo extendido son mecanismos relacionados, pero no idénticos. El punto de seguridad es la separación entre **gramática elegida por el programa** y **datos enlazados**, no el mero uso de la palabra prepare.

El plan puede ser personalizado a los parámetros o genérico, según el mecanismo y costos. Una empresa con muchos registros y otra con pocos pueden mostrar diferente rendimiento. Evaluar rendimiento con estadísticas adecuadas sin devolver filas de otro tenant. Un plan de ejemplo de SQLite usará un índice compuesto sobre tenant e id; no extrapolarlo a PostgreSQL. EXPLAIN sin ANALYZE produce un plan estimado; EXPLAIN ANALYZE ejecuta la consulta, un detalle importante en entornos autorizados. Nunca usar la segunda opción indiscriminadamente en escrituras de producción.

## Cómo observarlo

El programa de aula usa exactamente la misma sentencia para comparar A/1 y B/1. El índice compuesto se selecciona en ambos planes locales, pero las filas difieren. El valor id=1 es válido en dos empresas; el par (tenant,id) identifica el objeto. El plan no constituye prueba de autorización: el código eligió el tenant como dato. El aprendizaje consiste en inspeccionar por separado forma, plan y resultados.

**Preguntas:** ¿qué ocurre si no existe A/4? ¿Qué cambia si dos tenants tienen el mismo id? ¿Por qué medir el tiempo no demuestra aislamiento? Identifica qué capa debe determinar el tenant antes de enviar el argumento.

## Referencias

R293, R294, R295; consultar [fuentes primarias y versiones](../../docs/referencias.md).
