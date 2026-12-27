# 01 · Del conocimiento fragmentado a un sistema verificable

**Objetivo:** distinguir una solución técnicamente funcional de una solución resistente, operable y demostrable. Este proyecto se estudia después de los módulos 01–31, no como sustituto de sus fundamentos. El caso ficticio LAB32 combina documentos, flujo de intención de firma y recuperación limitada para consultas. Dos empresas de aula comparten infraestructura sin compartir datos. No se usa Firmatraza o Deepquery reales; son ejemplos del tipo de necesidad a la que se podría adaptar la arquitectura.

El problema de una organización no es solo autenticar: necesita preservar confidencialidad, consistencia, disponibilidad, trazabilidad, proporcionalidad, derechos de personas y capacidad de revertir. Un servidor que arranca sin errores no demuestra aislamiento. Un resultado negativo de auditoría en una URL tampoco demuestra que todas las rutas están protegidas.

Trabajaremos por capas: requisitos y amenazas; topología y host; edge y API; lógica y almacenamiento; criptografía; entrega y operación; recuperación; evaluación y gobierno. Cada decisión debe poder rastrearse a un requisito, una amenaza, una implementación, una prueba y una limitación. Si la prueba no se ejecuta, se registra como pendiente. Una defensa no compensa otra de forma automática (ejemplo: TLS no corrige autorización por objeto).

| Entregable | Qué permite comprobar |
|---|---|
| Aplicación ejecutable | contratos, estado, acceso, criptografía y fallos |
| Configuración candidata | separación de edge/red/DB/observabilidad |
| Pruebas | oráculos positivos, negativos, concurrencia y rollback |
| Expediente operativo | claves, restore, métricas, incidentes y salida |
| Gate | decisiones pendientes, no certificación |

Ver [ruta de aprendizaje](README.md), [laboratorio L01](laboratorios/L01-arranque.md). Todo el trabajo es de aula, con datos sintéticos y sin acceso a infraestructura real.
