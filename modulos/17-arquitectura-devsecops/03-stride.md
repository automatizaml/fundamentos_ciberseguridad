# 17.03 — STRIDE: hipótesis de amenazas y propiedades

[Índice](README.md) · [Laboratorio C](laboratorios/C-stride.md)

**Objetivo:** usar categorías de amenazas como preguntas de diseño, no como recetas de intrusión.

STRIDE agrupa clases de amenaza asociadas con propiedades de seguridad. Se aplica a componentes y flujos del DFD; el objetivo es encontrar supuestos no probados y definir controles. No es un scanner, una lista exhaustiva de vulnerabilidades ni una puntuación de severidad.

| Letra | Amenaza | Propiedad de diseño | Pregunta defensiva |
|---|---|---|---|
| S | Suplantación | autenticidad | ¿quién establece identidad de usuario, servicio o builder? |
| T | Alteración | integridad | ¿qué comprueba contenido, origen y versión? |
| R | Repudio | rendición de cuentas | ¿qué observación conserva una decisión, cuándo y por quién? |
| I | Divulgación | confidencialidad | ¿qué campos y recursos salen del ámbito? |
| D | Denegación | disponibilidad | ¿qué límites y recuperación se requieren? |
| E | Elevación | autorización | ¿qué capacidades tiene cada actor y proceso? |

El registro de amenazas usa identificador, objetivo (nodo o flujo), categoría, propiedad requerida y requisito relacionado. Por ejemplo T04 señala F04 y pide separación por tenant al acceder a documentos. T07 señala F09 y requiere identidad de artefacto. No prueba que el problema exista; expresa qué propiedad podría incumplirse. El resultado de un examen de amenaza será un requisito con oráculo y evidencia o una incertidumbre explícita. Un nodo puede tener varias amenazas y una amenaza puede involucrar más de un flujo.

Las diez hipótesis del aula cubren S1, T2, R2, I2, D1, E2. El conteo solo describe el catálogo seleccionado. No debe inferirse prioridad por frecuencia, ni saturar el registro inventando una entrada para cada celda si no se conoce el contexto. Al añadir un actor o flujo, revisar amenazas existentes y explicar qué cambió. stride.py verifica que objetivos y categorías existan y que los ids no se repitan. No genera automáticamente amenazas reales ni acreditación.

## Amenaza → requisito → evidencia

T06: un worker puede recibir una tarea cuya identidad, ámbito o acción no corresponden al actor autorizado. Propiedad: limitación de alcance. Requisito R06: el contexto de trabajo conserva actor, tenant, recurso y acción, y se reevalúa el permiso antes de procesar. Ejemplo de test positivo y negativo: un contexto A/D-1 válido y un contexto de A que referencia B/D-2 denegado. El test de modelo no demuestra que la cola real haya autenticado al productor ni protegido mensajes.

Para amenazas de privacidad y seguridad de IA pueden requerirse técnicas adicionales, análisis de abuso del propósito y protocolos de modelado específicos; STRIDE no determina por sí solo un tratamiento legal o de seguridad humana.

**Actividad:** formula tres nuevas hipótesis sobre respaldos y observabilidad, asignando objetivo, propiedad y requisito; distingue condición a comprobar de un escenario de ataque. No incluyas destinos reales. Referencias R273, R274.
