# 19.02 — XSS: parser HTML, codificación contextual y límites de una prueba

[Índice](README.md) · [Laboratorio 02](laboratorios/L02-html_seguro.md) · [Código](codigo/html_seguro.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

## El problema: datos que adquieren significado de código

Cross-site scripting ocurre cuando contenido no confiable alcanza un contexto que el navegador interpreta como instrucciones activas, bajo autoridad de la página. Puede surgir desde respuesta inmediata, datos almacenados (título, comentario, documento, mensaje) o una transformación del DOM en el cliente. Clasificar como reflejado, persistente o DOM-based ayuda a seguir los flujos, pero el control se decide por **contexto de salida** y sumidero. Un mismo título puede aparecer en texto visible, atributo, JSON, enlace o JavaScript; cada gramática tiene reglas distintas.

El parser HTML procesa tokens y construye nodos. En texto de elemento, caracteres que representan delimitadores deben codificarse para que se interpreten como texto. En atributo entrecomillado, además importa no cerrar el delimitador. Una codificación HTML no resuelve por sí sola datos dentro de JavaScript, CSS o una URL con esquemas activos. Evitar contextos de ejecución; cuando se requiere una URL, definir primero su política de esquema/destino. No concatenar datos en código JavaScript, ni introducirlos en manejadores de eventos, estilos ejecutables o nombres de etiquetas. No confiar en filtros que eliminan unas palabras o caracteres: distintos parsers y decodificaciones pueden producir resultados inesperados. No hay necesidad de aprender payloads ofensivos para comprobar si se preserva estructura.

| Contexto | Patrón defensivo |
|---|---|
| Texto de elemento | Escape HTML por la plantilla o textContent |
| Atributo ordinario fijo entrecomillado | Escape contextual; nombre y propósito fijos |
| URL | Lista permitida de destinos/esquemas + codificación apropiada |
| JavaScript/CSS | Evitar interpolación de datos no confiables en código |
| HTML rico | Modelo de formato tipado o sanitización mantenida específica; no escape indiscriminado si se requiere markup |

En Python, html.escape(..., quote=True) convierte caracteres especiales para texto/atributos HTML de este caso cerrado. El programa render produce un único elemento p con atributo title fijo y texto. Usa HTMLParser real para contar tags, recuperar atributo y verificar texto literal. El valor Informe <Q1> & "Marco" representa una entrada legítima que debe preservarse, no ejecutarse como HTML. La salida codificada mantiene la estructura de un solo p. HTMLParser no implementa íntegramente el navegador: no hay ejecución JavaScript ni parser HTML5 completo, así que la prueba acredita el contrato de representación, no inmunidad universal frente a XSS.

Los frameworks modernos tienden a escapar interpolaciones de texto, pero puntos de escape explícitos (HTML crudo, manipulación DOM, librerías de render/markdown, atributos URL y widgets) deben revisarse. Guardar texto original en base cuando es necesario conservar significado, y codificar al emitir hacia un contexto particular. Evitar doble codificación: si guardas entidades HTML como dato y luego escapas otra vez, el usuario puede ver entidades literales. No desescapar después de sanitizar sin revisar el destino.

**Práctica:** inspeccionar HTML resultante, lista exacta de tags y atributo. Comprobar que texto y atributo decodificados por el parser conservan el original; rechazar longitud y tipos incorrectos. El caso cerrado no se extiende automáticamente a SVG, MathML, template literals o contenido activo.

## Referencias

R329, R330, R331; consultar [fuentes primarias](../../docs/referencias.md).
