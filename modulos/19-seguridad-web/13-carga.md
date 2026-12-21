# 19.13 — Seguridad de cargas: multipart, tamaño, tipo y validación por parser

[Índice](README.md) · [Laboratorio 13](laboratorios/L13-carga.md) · [Código](codigo/carga.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Un upload cruza fronteras múltiples: usuario → servidor web → almacenamiento → parser → worker → visor/descarga. El contenido puede ser legítimo, mal formado, inesperado o consumir recursos desproporcionados. No se trata sólo de extensión. El nombre de archivo, Content-Type, tamaño declarado y cualquier metadato suministrado por cliente son afirmaciones no confiables. El nombre se trata como etiqueta para mostrar, nunca como ruta. La política debe definir formatos admitidos por necesidad de negocio, límites y procesamiento autorizado.

Un tipo MIME informado por el cliente no inspecciona bytes. Una firma de archivo (magic bytes) puede orientar la identificación, pero no demuestra que el formato completo sea válido o seguro. Validar mediante parser mantenido apropiado según formato, con límites, aislamiento y control de red/archivos. Un archivo puede activar parsers complejos, referencias externas, metadatos, objetos embebidos o contenidos activos. Aceptar sólo los tipos necesarios, validar estructura real, no convertir archivo desconocido en tipo activo por estrategia de detección. Evitar usar extensión como permiso definitivo. Para texto, acordar codificación, longitud, caracteres de control y uso posterior; puede contener markup literal legítimo, pero debe escaparse al renderizar.

Multipart/form-data integra partes con headers y contenido; la biblioteca debe limitar cantidad de campos/archivos y tamaño de cada parte. FastAPI UploadFile puede usar un archivo spooled que pasa de memoria a disco según implementación, no significa límite total ni aislamiento automático. Configurar límites en reverse proxy, framework, parser, almacenamiento y worker; una parte no debe superar cuota de usuario ni disco de temporal. No confiar sólo en Content-Length, ya que algunos flujos no lo proporcionan o es incorrecto. Leer streaming de forma acotada, contar bytes reales, manejar cancelación y fallo, cerrar recursos. Plazo de lectura y concurrencia reducen consumo por solicitudes lentas. Una carga parcialmente fallida debe limpiarse y no registrarse como publicada.

```mermaid
flowchart TD
 A[Autorización de carga] --> B[Cuota y lectura acotada]
 B --> C[Staging privado y digest]
 C --> D[Validación de formato y modelo de revisión]
 D --> E{Evidencia válida}
 E -->|No o pendiente| F[Cuarentena]
 E -->|Sí según política| G[Promoción autorizada]
 G --> H[Descarga o procesamiento por ACL]
```

carga.py admite sólo text/plain UTF-8 de aula y procesa BytesIO por bloques hasta 4096 bytes. No interpreta PDF, imagen ni multipart. Rechaza exceso, tipo desconocido, UTF-8 inválido, vacío y controles C0 excepto tab/newline/cr; no sanitiza texto rico, ni detecta malware. Calcula SHA-256 real y retorna estado CUARENTENA: hash identifica los bytes, no prueba ausencia de contenido peligroso. Las cargas no se exponen públicamente tras este paso. En pruebas, exactamente 4096 bytes pasa, 4097 no; verificar límites reales del parser y servidor en staging separado. La app ASGI de la lección 27 ensaya streaming de JSON, no multipart: no confundir ambos contratos.

Para Firmatraza, preservar bytes exactos del documento firmado y hash; si se transforma un PDF para preview, tratarlo como artefacto derivado distinto y no confundir con evidencia original. Para Deepquery, indexar texto extraído sólo tras revisión, y considerar documentos como entrada no confiable para agentes.

## Referencias

R349, R350, R351; consultar [fuentes primarias](../../docs/referencias.md).
