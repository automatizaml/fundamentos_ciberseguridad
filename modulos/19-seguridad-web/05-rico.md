# 19.05 — HTML enriquecido, Markdown, sanitización y contenido RAG

[Índice](README.md) · [Laboratorio 05](laboratorios/L05-rico.md) · [Código](codigo/rico.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Una interfaz documental puede requerir párrafos, listas, enlaces y texto destacado, pero aceptar HTML arbitrario es una ampliación radical de superficie. **Codificar, validar y sanitizar son mecanismos distintos**. Codificación preserva datos en contexto; validación comprueba un contrato; sanitización transforma markup no confiable a un subconjunto permitido mediante parser adecuado. No escribir sanitizadores caseros basados en regex para HTML general: pueden fallar con nesting, entidades, namespaces, mutaciones y variantes de parsing. No desinfectar texto y reintegrarlo después en un contexto distinto sin nueva revisión.

Un diseño más controlable para un editor de notas es representar bloques tipados: párrafo, destacado, énfasis; cada bloque tiene texto literal y ningún atributo arbitrario. El renderer elige etiqueta de una tabla fija y escapa el texto. El alumno puede añadir un nuevo tipo sólo mediante cambio explícito de código y revisión de contrato, no desde entrada. No admite imágenes, URLs, estilos ni HTML raw; importante distinguir limitación funcional de protección. Este patrón puede adaptarse a estructuras de editor JSON con esquema, profundidad y longitud acotados. Validar antes de renderizar, y aplicar escape en el contexto final, incluso si el dato vino de una base histórica.

Si se requiere HTML rico de terceros, elegir sanitizador mantenido y compatible con parser del navegador, configurar lista explícita de elementos/atributos/protocolos conforme a finalidad, probar versión y actualizaciones, y evitar convertir resultado sanitizado en strings que se reinterpreten después. Aplicar CSP y aislamiento de contenido cuando corresponda. Renderizado Markdown no es automáticamente seguro: depende de la biblioteca, configuración de HTML embedded, enlaces, plugins y cómo se consume el resultado. Deshabilitar HTML crudo si no es necesario, proteger URLs de enlaces y previsualizaciones. Para un resultado de Deepquery, el modelo de IA genera contenido no confiable para la interfaz; no elegir herramientas de ejecución o HTML por instrucciones internas del texto.

En rico.py la estructura acepta hasta 8 bloques, texto 1–120 caracteres y exactamente dos claves. Cada etiqueta proviene de TAGS. El caso <anexo> es texto literal, y "Contrato A & B" conserva ampersand mediante escape. La prueba rechaza tipo no permitido, propiedad extra y exceso de bloques. No hay sanitización de HTML general ni biblioteca de terceros. Para verificar un editor real requerir pruebas de documentación, parser y navegador, actualización de dependencia, flujos de pegado, importación de Markdown, vista previa y exportación.

**Ejercicio:** diseña un esquema de bloque tabla o enlace. Antes de programarlo, define sus tipos, límites, allowlist de destino, cómo se renderiza y qué pruebas tienen significado. No basta repetir el método de texto si el contexto cambia a URL.

## Referencias

R329, R330, R334; consultar [fuentes primarias](../../docs/referencias.md).
