# 20.51 — Profundización: consumir aprobación y registrar efecto en una transacción

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L36-aprobacion_sqlite.md) · [Código](codigo/aprobacion_sqlite.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### La aprobación es autorización pendiente, no efecto

Si un aprobador permite una solicitud de revisión y el worker marca usado=1 antes de insertar tarea, error puede consumir aprobación sin efecto. Si inserta tarea antes de marcar usado, reintento puede duplicarla. El efecto transaccional local debe estar vinculado a la misma aprobación, con constraint único y condiciones sobre hash, actor, tenant, acción, versión, expiración y usado=0. Antes se revalida permiso de negocio; no confiar en bool de input cliente. La aprobación tampoco reemplaza autenticación. En acciones hacia otro sistema, la tabla de efecto local puede ser outbox para entrega deduplicada y reconciliación; no afirmar atomicidad del servicio externo.

Aprobacion_sqlite.py crea tabla de aprobaciones y efectos en memoria. Una actualización condicional exacta consume sólo si todos los campos coinciden. Si rowcount=1, se inserta efecto REVISION_SOLICITADA de id único; ambas en la transacción. Primer args doc2 denegado; versión 2 cuando aprobación v1 false; flag autoridad false; doc1 correcto true; segundo consumo false, un único efecto. Una prueba crea trigger que aborta INSERT: la transacción hace rollback de usado a 0. No hay proceso de firma, envío real ni DB externa. La autoridad booleana viene de fixture; en real, verificar actor, tenant y permiso dentro de transacción o sistema transaccional coherente.

### Protocolo de aprobación pedagógico

1. Mostrar propósito y datos exactos del acto a humano autorizado, sin aprobar en su nombre.
2. Crear registro ligado a identidad/verificación, versión, fingerprint de argumentos y plazo; si más de un aprobador, independencia de roles.
3. Ejecutor recibe id de aprobación, no un "aprobado=true" del LLM.
4. Validar autoridad/estado vigentes y consumir atómicamente; registrar efecto idempotente.
5. Enviar desde outbox sólo si autorizado; si entrega incierta, reconciliar sin duplicar.
6. Auditar versión y resultado, no datos privados en logs.

Caso Firmatraza: el agente puede preparar solicitud de firma; no debe firmar en nombre de humano, ni cambiar documento tras aprobación. La aceptación sobre hash/versión distinta requiere confirmación específica. Caso Deepquery: exportar información a otro sistema exige flujo de autorización y revisión, no confiar en texto del modelo. Define expiración de aprobación acorde al negocio y cambios de datos.

**Ejercicio:** en rollback del efecto, ¿aprobación sigue disponible? Sí si no cambió autoridad y se cumplen condiciones en nuevo intento. No permitir reintentos indiscriminados si side effect externo incierto.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L36-aprobacion_sqlite.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R422, R417, R428 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
