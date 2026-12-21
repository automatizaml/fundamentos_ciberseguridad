# 18.23 — SQLSTATE, errores, observabilidad y tratamiento de fallos

[Índice](README.md) · [Laboratorio W](laboratorios/W-errores.md) · [Código](codigo/errores.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio W.

Los fallos del motor son parte de la interacción. Diferenciar error de sintaxis/configuración (defecto a corregir), restricciones (regla de datos), autorización, concurrencia/transitorios, cancelación y conexión. Los SQLSTATE son códigos estándar o específicos de PostgreSQL; comparar códigos, no texto localizado de excepción. No enviar al navegador el mensaje completo del driver, porque puede contener SQL, nombres, valores y detalles de infraestructura.

| SQLSTATE | Familia conceptual | Decisión de aplicación |
|---|---|---|
| 23505 | Violación de unicidad | Conflicto de negocio si se identifica la regla correspondiente; salida mínima |
| 23503 | Referencia inexistente | Validar contrato/FK; mensaje sin revelar existencia ajena |
| 42501 | Privilegio insuficiente | Denegar; revisar identidad/rol y permiso, no elevar automáticamente |
| 40001 | Falla de serialización | Rollback y reintentar transacción completa con límite |
| 40P01 | Deadlock | Rollback; evaluar orden de locks; retry acotado |
| 57014 | Cancelación | Distinguir timeout/cancelación en diagnóstico interno, no ejecutar sin control |

El estado HTTP depende de contrato: un 403 frente a 404 puede revelar existencia, por ello una aplicación multitenant puede responder 404 tanto para no existente como no autorizado en ciertos recursos. Para operaciones de negocio, 409 puede indicar conflicto de versión o duplicado sin exponer valores. Un 503 puede representar operación temporalmente no disponible; no indicar reintento automático si se desconoce si commit ocurrió. Tras pérdida de conexión cerca de commit, resultado puede ser incierto: reconciliar mediante clave de idempotencia y estado persisted, no repetir efectos externos sin verificar. La semántica de retry debe considerar clasificación de operación y presupuesto. No reintentar errores de datos o permisos como si fueran transitorios.

Una excepción debe provocar rollback cuando corresponde. La conexión de pool debe volver a estado limpio o descartarse. Para auditoría, registrar categoría, correlación y contexto seguro; si es un incidente, preservar evidencia sin volcar filas privadas ni credenciales. Probar el error intencional de aula, resultado de rollback, estado de conexión y efecto de siguiente petición. No usar el mensaje de error como oráculo de disponibilidad de otro tenant. Los códigos mapping en errores.py son didácticos, no se generan desde PostgreSQL en esta edición; la suite verifica que no se devuelve texto bruto. Para un driver real acceder al atributo de SQLSTATE, no parsear texto de excepción.

**Criterio:** si no se sabe si se confirmó, el estado es incierto y necesita reconciliación. Los fallos de autorización jamás justifican reemplazar la cuenta de runtime por otra más privilegiada.

## Referencias

R308, R309, R319; consultar [fuentes primarias y versiones](../../docs/referencias.md).
