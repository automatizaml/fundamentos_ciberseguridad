# 20.37 — Tool calling: schemas, PEP/PDP y autoridad efectiva

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L29-herramientas.md) · [Código](codigo/herramientas.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Herramienta declarada no equivale a permiso

Tool calling permite que el modelo proponga función y argumentos. El host valida schema y decide ejecución. Debe existir catálogo de herramientas con propietario, versión, parámetros, recursos, tipo de acto, side effects, scopes, límites, modo de confirmación y error. No exponer una función genérica de shell, SQL, HTTP arbitrario o libre descarga si el objetivo es consultar un documento específico. Los argumentos no contienen identidad autoritativa: subject/tenant/roles provienen de sesión/servicio validado, no del modelo. Un identificador de recurso se evalúa bajo autoridad cada vez.

| Tool | Datos de entrada | Authority | Efecto |
|---|---|---|---|
| consultar_documento | doc_id | rag:read + ACL | Lectura acotada |
| buscar | consulta/limit | búsqueda tenant | IDs permitidos |
| preparar_borrador | DTO permitido | rol editor + permiso | Propuesta no final |
| solicitar_revision | doc/version | acción permitida + aprobación | Crea tarea |
| firmar/enviar exportación | No expuesto por defecto al agente | Flujo humano específico | Alto impacto |

Define PEP fuera del modelo, PDP con contexto vigente, ejecución aislada y revalidación en repositorio. Un resultado sólo incluye proyección necesaria para respuesta; si se devuelve secret/token o dato de otro cliente, ya cruzó frontera. PEP no debe aceptar string de comando como argumento ni interpretar valor de herramienta como nueva política. Asegura que cada invocación tiene run_id/correlación, actor/subject y tenant; event logs de nombre y outcome sin argumentos confidenciales. Tool registry no coincide con scope sin mapeo explícito.

Herramientas.py exige set exacto de dos campos, doc int (bool rechazado por type), operación fija y permiso/objeto de contexto. Una lista de docs de aula representa autoridad obtenida previamente, no ACL completa. No se ejecuta ninguna herramienta: sólo contrato. En despliegue, la herramienta vuelve a probar autorización antes de efecto, no confiar en pre-check porque puede cambiar ACL. Usa política de idempotencia, presupuesto y aprobación del módulo. Probar error de schema, doc fuera de ACL, tool no habilitado, cuenta revocada, multi-tenant, versión obsoleta.

**Pregunta:** una función de búsqueda con acceso a todas las colecciones y filtro dentro del prompt confunde ejecución con política. El filtro se impone servidor y/o índice antes del resultado.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L29-herramientas.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R427, R428, R429 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
