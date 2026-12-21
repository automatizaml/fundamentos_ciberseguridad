# 19.03 — JavaScript, DOM, fuentes y sumideros: prevención en frontend

[Índice](README.md) · [Laboratorio 03](laboratorios/L03-dom.md) · [Código JS](frontend/dom.mjs).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

## La frontera posterior a la respuesta HTTP

El DOM es el modelo de documento que usan scripts para localizar, leer, crear y actualizar nodos. Aunque el HTML inicialmente recibido esté correctamente escapado, JavaScript puede leer propiedades de URL, mensajes entre ventanas, datos de API, almacenamiento local o atributos y pasarlos a un sumidero que vuelve a interpretar HTML. El problema DOM-based se decide en ese flujo cliente, no necesariamente en el servidor. La autorización sigue viviendo en el backend; un control visual de frontend no impide que se llame a una API por otra vía.

Un enfoque defensivo empieza identificando fuentes y sumideros: texto de usuario, respuesta JSON, metadatos de archivo, resultados RAG, mensajes postMessage, query de navegación. Cada valor tiene tipo y propósito; seguirlo hasta rendering. textContent asigna texto en el nodo; createTextNode permite crear un nodo de texto. setAttribute es apropiado sólo para atributos de nombre fijo con semántica permitida; atributos de navegación y eventos necesitan políticas adicionales. innerHTML y funcionalidades de HTML crudo son puntos que deben justificarse y revisarse; no usarlas para mostrar texto. Eval y mecanismos de ejecución dinámica de código no son parsers de datos. JSON.parse interpreta datos JSON, no evalúa código, pero sus propiedades pueden terminar luego en otro sumidero.

Ejemplo de adaptación a una interfaz:

```javascript
const titulo = respuesta.titulo; // dato del servidor, no HTML
const nodo = document.createElement("p");
nodo.textContent = titulo;
contenedor.appendChild(nodo);
```

La fuente puede ser confiable para un propósito y no para otro: una respuesta autenticada de la API puede contener el título que escribió otro miembro de la empresa; eso no autoriza su interpretación como HTML. Los datos enriquecidos del modelo RAG requieren el mismo tratamiento. Una revisión de React/Next.js debe identificar HTML explícitamente crudo, serialización de datos SSR, props al cliente, markdown renderizado, componentes de terceros y contenido de edición enriquecida. React normalmente escapa datos interpolados en texto; no se debe asumir que evita todo contexto peligroso, especialmente si se desactiva la protección o se manipula el DOM directamente.

Trusted Types, donde esté soportado y correctamente configurado, permite restringir ciertos sumideros de inyección a objetos de confianza producidos por políticas; no es sanitizador por sí mismo ni permiso para marcar cualquier contenido como confiable. Usar políticas estrechas y pruebas de compatibilidad. CSP complementa la reducción de sumideros inseguros, no la reemplaza.

En Node, frontend/dom.mjs tiene una función de escritura textContent, destino interno por mapa y comparación URL.origin sobre fixtures. dom.test.mjs utiliza un doble de nodo cuyo setter de HTML falla si la función lo invoca, y verifica que el texto literal llegue al setter esperado. Node utiliza un parser WHATWG URL real; el nodo es un objeto de prueba, no DOM real. Los nueve tests no acreditan comportamiento de un navegador, CSP ni ejecución de HTML.

**Práctica de revisión:** crea una tabla fuente → transformación → sumidero → tipo esperado → prueba. Incluye la vista de documento, vista de chat y notificación. El caso negativo usa una opción de ruta no reconocida y tipos/largos fuera de contrato; no se ejecuta contenido activo.

## Referencias

R329, R330, R332; consultar [fuentes primarias](../../docs/referencias.md).
