# 20.31 — Idempotencia, concurrencia y efectos de negocio

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L25-idempotencia.md) · [Código](codigo/idempotencia.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### El efecto, no el número HTTP

Pérdida de respuesta, reintentos de frontend, redelivery de cola y doble clic pueden repetir actos. Idempotency-Key permite asociar una intención con resultado persistido bajo contrato; no es autorización. Si una operación se repite con la misma clave pero distinto cuerpo, conflicto, no sobrescribir el primer acto. La clave se vincula a tenant, actor, acción y recurso/huella de representación canonicalizada según contrato. Revalidar identidad y permiso antes de devolver resultado antiguo; una baja no debe recuperar información por idempotencia. Definir TTL según vida de negocio y si una key vencida puede crear otro acto; las firmas necesitan unicidad de operación más allá de TTL corto.

El ledger de aula usa tuple (tenant, actor, accion, clave) y hash JSON ordenado del cuerpo. Primer acto crea, segundo idéntico entrega resultado repetido, tercero distinto conflicto. No generalizar esa canonicalización a todos JSON (números, Unicode, claves duplicadas, arrays, sobrecarga); el contrato del fixture es de datos simples. Diccionario y contador secuenciales no son transacción ni garantía de concurrencia.

### Diseño DB/outbox

En PostgreSQL unique constraint de intención por namespace, transacción que inserta ledger, comprueba estado de recurso, realiza mutación y escribe outbox. Worker lee outbox y entrega a servicio externo según contrato deduplicado. Una transacción local no controla un efecto externo; exactamente una vez extremo a extremo no surge de un commit local. Si falla respuesta tras acción, reintentar con misma key y reconciliar. Si fallo antes del commit, rollback deja estado inicial. Optimistic concurrency con versión y CAS impide actualizar una versión vieja de documento. No ejecutar llamada irreversible dentro de transacción larga sin estrategia; evita lock excesivo, timeouts, y maneja incertidumbre.

Ejemplo firma: estado BORRADOR→PENDIENTE_FIRMA→FIRMADO, una aceptación asociada a hash/versión y firmante. Detectar intento sobre otra versión y confirmar que el segundo no genera evidencia duplicada. Si una prueba de UI muestra éxito dos veces, el ledger debe mostrar un acto. Auditar decisión, efecto y correlación, no token. SQLite refresh del módulo demuestra rollback concreto, no prueba exactamente-una-vez externa.

**Pregunta:** dos tenants eligen misma clave k1, no deben compartir resultado. Namespace y autorización son necesarios incluso para lectura del ledger.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L25-idempotencia.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R382, R422, R418 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
