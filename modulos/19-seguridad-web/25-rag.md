# 19.25 — Seguridad de agentes RAG: datos no confiables, herramientas, permisos

[Índice](README.md) · [Laboratorio 25](laboratorios/L25-rag.md) · [Código](codigo/rag.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Un RAG empresarial reúne contenido de distintos orígenes y lo presenta a un modelo, que puede elaborar respuesta o pedir herramientas. El documento recuperado es datos; puede contener texto que parezca instrucción, no autoridad de seguridad. Al igual que XSS mezcla datos con markup y SSRF mezcla referencias con conectividad, un agente podría confundir información de documentos con instrucciones de negocio. Se debe separar canal de instrucciones del sistema, datos del usuario, contexto recuperado y resultados de herramientas, pero delimitadores o prompts por sí solos no constituyen una frontera confiable. La decisión de permitir una herramienta debe residir fuera del modelo.

El backend resuelve actor, tenant y recurso, número máximo de resultados, finalidad y revisión de ACL antes de recuperar fragmentos (módulo 18). Las operaciones ofrecidas al agente son de catálogo fijo, con parámetros tipados y validación, autorización de nuevo al ejecutar y salida mínima. No aceptar SQL libre, comandos de host, URL libre, nombres de archivos o credenciales seleccionadas por modelo. Si herramienta requiere egreso, usar adaptador de catálogo de la lección 11. Si requiere escritura irreversible, diseñar confirmación humana/contextual, transacción e idempotencia. No confiar en que el modelo responda "no puedo" como única medida de seguridad, ni en que una clasificación de confianza sea cierta. Tratamiento de contenido individual: sanitización de salida según contexto, proyecciones y revisión de cola, no ejecución directa de objetos generados.

Deepquery: un fragmento de un documento A puede contener nombres/id de B, pero eso no crea afiliación. El modelo puede sugerir la herramienta resumen con id determinado: el servicio verifica criterio tenant y ACL reales. Cache incluir autoridad y revisión; mensajes de herramientas no deben contener datos de acceso innecesarios. Los links que produce el modelo se procesan como datos (mapa de destinos) y el resultado se representa como texto/bloques tipados. En caso de petición no autorizada, respuesta categórica y sin datos del recurso. No registrar prompts/documentos enteros por defecto; obtener evidencia de decisión sin contenido. Controlar límites de tokens, concurrencia, cuota de llamadas, costo, memoria y tiempo de procesamiento.

rag.py recibe solicitud estructurada con exactamente accion=resumen e id entero, y aplica obtener del fixture para lectura. No usa modelo, servicio externo, vector, ni realiza llamada a una API real. Rechaza acción no conocida, propiedad tenant extra y acceso ajeno. El actor/tenant viene del contexto de llamador autorizado en diseño; en modelo es parámetro sintético, no autenticación ni integración de servicio. No evalúa resistencia de un LLM a instrucciones adversas; el oráculo prueba el contrato de la capa de herramienta, independiente de quién propuso operación.

**Ejercicio:** define una herramienta que lista documentos y otra que solicita generación de resumen. Especifica sus argumentos, ACL, cuotas, respuesta y qué operación requiere confirmación. Añade una propuesta de matriz de revalidación ante revocación y cambios de origen.

## Referencias

R344, R357, R372; consultar [fuentes primarias](../../docs/referencias.md).
