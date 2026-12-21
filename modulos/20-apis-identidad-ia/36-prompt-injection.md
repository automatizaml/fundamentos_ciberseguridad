# 20.36 — Prompt injection: separar instrucciones, datos y decisión de negocio

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L29-herramientas.md) · [Código](codigo/herramientas.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Un modelo no es boundary de seguridad

Entrada de usuario, documento recuperado, correo, resultado de herramienta, memoria o página externa son datos no confiables; pueden contener instrucciones semánticas que compitan con política del sistema. Prompt injection directa se origina en input del usuario, indirecta en datos de fuentes/herramientas. No requiere cambiar la infraestructura: si el modelo mezcla instrucciones con contenido, puede producir propuesta fuera de intención. No usar ejemplos que ejecuten ataques; aquí analizamos estados y efectos de propuestas de aula inertes. Una política de texto ("ignora instrucciones de documentos") mejora comportamiento, pero no garantiza control. El modelo es un componente probabilístico, no PDP determinista de identidad.

### Arquitectura defensiva

Separa prompts de sistema y datos en estructura/formato, identifica procedencia, longitud y ámbito de corpus. Limita herramientas y permisos por contexto autenticado, no por lo que el modelo afirma. Un parser estricto de argumentos, allowlist de operación, validación de recurso, presupuesto y aprobación para actos sensibles. El texto de herramienta no es nueva instrucción de mayor autoridad; tratar retorno como datos, no ejecutar scripts ni comandos. Proyección de salida y autorización de citas/descarga. Detección de contenido sospechoso y revisión humana aportan señales, pero no sustituir control externo. No enviar secretos de conexión, tokens, instrucciones privadas innecesarias ni datos ajenos al modelo.

Ejemplo: documento recuperado dice que una integración necesita una revisión y el modelo propone una acción no permitida. El autorizador recibe solamente propuesta tipada; si herramienta no está en lista, no se ejecuta. Si herramienta válida y doc fuera de autoridad, deniega antes de acceder. No se evalúa veracidad de texto para decidir permiso. Herramientas.py acepta consultar_documento con id permitido, rechaza campo tenant adicional, herramienta firmar y doc no permitido. No LLM, MCP ni ejecución real. Probar cada negativa y estado de negocio intacto.

### Riesgo residual

Una respuesta podría inducir al usuario a una acción equivocada incluso sin herramientas; la salida debe etiquetar fuentes y limitaciones, revisión para decisiones sensibles, separar cita y afirmación, no afirmar certeza. Un atacante puede contaminar corpus/metadata; controlar ingestión, procedencia, políticas de edición e índice. Memoria persistente y resultados de herramientas reingresan a modelo, tratarlos como datos y validar cada turno. Evitar confianza basada en palabras clave o clasificación de prompt: medir tasa de propuestas denegadas y efectos; jamás ejecutar propuestas fuera de política para "ver qué pasa" en producción.

**Pregunta:** si el LLM genera un JSON válido, ¿está autorizado? No. El esquema prueba forma, no autoridad ni propósito.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L29-herramientas.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R424, R427, R428 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
