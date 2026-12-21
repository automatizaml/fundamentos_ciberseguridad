# 16.16 — Retest, revisión de causa raíz y evidencia comparativa

[Índice](README.md) · [Laboratorio O](laboratorios/O-retest.md)

**Objetivo:** decidir cuándo una corrección puede considerarse verificada en un ámbito y cuándo la conclusión sigue abierta.

El retest intenta responder a una pregunta distinta de un escaneo general. Recupera la propiedad que falló, las condiciones originales y el conjunto de evidencia. A continuación ejecuta la misma comprobación sobre la revisión candidata y comprueba requisitos adyacentes. La corrección se dirige a una causa raíz; ocultar el mensaje o modificar la clasificación no garantiza que el comportamiento subyacente haya cambiado.

Una línea de base comparable debe compartir caso, contrato, fixture y alcance. Cambia la revisión del artefacto de forma explícita. Si cambia el fixture o requisito, se puede diseñar una validación nueva, pero no declarar que confirma el mismo caso sin reconciliación. Se distinguen el resultado de test y la procedencia de la observación.

| Baseline | Después | Regresiones | Dictamen |
|---|---|---|---|
| falla observada | pasa observado comparable | pasan | VERIFICADO_LAB |
| falla simulada | pasa observado | pasan | DEMOSTRACION |
| falla | falla | cualquiera | PERSISTE |
| falla | pasa | alguna falla | REGRESION |
| falla | pasa | alguna bloqueada o ausente | PENDIENTE |
| contratos/fixtures diferentes | cualquiera | cualquiera | NO_COMPARABLE |

El modelo exige procedencia observada en ambos para VERIFICADO_LAB. Los valores son etiquetas de evidencia, no comprobación de autenticidad del historial; nadie debe cambiar una etiqueta simulada por observado para lograr cierre. En la entrega, los baselines de fallas de seguridad son simulados; por tanto no se afirma cierre de defectos reales. La aplicación actual sí ejecuta 12 contratos. La falla operativa controlada de la transacción se observa realmente con rollback.

## Regresiones horizontales y verticales

Una corrección de aislamiento tiene que conservar accesos legítimos del mismo tenant, denegaciones para otros tenants, rol inactivo, documento homónimo, permisos de lectura y de modificación. Separar la prueba específica del caso original y la batería de controles relacionados. Para una base de datos, comparar filas completas, FK, efectos de auditoría y capacidad de recuperación. Para una modificación de workflow, comprobar secuencias permitidas y rechazadas y confirmar versión final. No confiar en una prueba que solo reproduce la respuesta.

El programa retest no ejecuta otra revisión, únicamente decide sobre observaciones estructuradas. Esto permite practicar revisión de evidencia sin introducir una versión insegura desplegable. Para utilizar el método en un sistema propio se requiere autorización, identificadores de artefacto comprobables y un plan de pruebas de su entorno.

**Actividad:** usa la línea de base sintética con falla de auditoría del fixture y los resultados actuales. Haz la clasificación correcta; introduce un bloqueo de regresión y registra cómo cambia la decisión. Propón qué evidencia real sería necesaria para sustituir DEMOSTRACION por VERIFICADO_LAB.

Referencias: R255, R251, R256.
