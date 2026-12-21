# 19.15 — Contenedores ZIP, presupuestos de descompresión y extracción segura

[Índice](README.md) · [Laboratorio 15](laboratorios/L15-archivo_zip.md) · [Código](codigo/archivo_zip.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Formatos contenedores pueden incluir archivos y metadatos adicionales. ZIP puede representar múltiples miembros, nombres, directorios, compresión y atributos. En sistemas de importación o procesamiento documental, una biblioteca que extrae a disco puede crear archivos inesperados o consumir más espacio que el archivo original. El riesgo se relaciona con ruta/destino de cada miembro, enlaces, duplicados, cantidad, tamaño comprimido/descomprimido, profundidad y errores. No todos los metadatos son confiables. Antes de descomprimir, definir política del formato según negocio, identidad permitida de miembros, límite total y control de recursos del parser. No ejecutar contenido del archivo ni abrir adjuntos para verificarlo.

En aula no se requiere extraer: archivo_zip construye un ZIP en memoria con una lista cerrada de dos nombres, documento.txt e indice.txt. Usa ZIP_STORED, orden y fecha fija; comprueba repetibilidad. Inspecciona bytes acotados, conjunto de nombres, cantidad y duplicados, método de almacenamiento, tamaño por miembro y total. No acepta compresión ni password; no es una herramienta genérica de descompresión. La biblioteca zipfile comprueba integridad CRC al leer miembro, que no es autenticidad criptográfica. El programa luego calcula SHA-256 por miembro para identidad de bytes. Un archivo truncado o no ZIP devuelve None; no vincula digest a autoría. No se llama extract, extractall ni escribe miembros a disco, por tanto la seguridad de extracción real es un pendiente separado.

Si un producto necesita importar Office, recordar que varios formatos de documento son contenedores con relaciones y XML. No basta comprobar que es ZIP válido; un DOCX/XLSX puede requerir parsers especializados, validación de componentes, límites de descompresión y control de relaciones/referencias externas. No usar archivos privados para probar. Si hay extracción autorizada, preferir operación aislada con destino nuevo privado y conjunto de miembros permitido, límites globales y por miembro aplicados también durante lectura, sin ejecutar contenido y con política que rechace tipos de entrada no necesarios (p. ej. enlaces y objetos especiales). Validar cada ruta y semántica con una librería mantenida, no inventar extractor general en este curso. Considerar archivos anidados, compresión, CPU/memoria, temporales y cancelación; el filtro de ratio es una señal complementaria, no presupuesto suficiente.

El ejemplo devuelve dos miembros, 231 bytes y determinismo en el entorno observado. Prueba un miembro de nombre permitido, otro nombre ordinario no previsto dentro de ZIP en memoria y truncado. No usa nombres dirigidos a rutas del host, archivos externos, archivos de clientes ni muestras peligrosas. La validación del formato completo de documentos y antivirus/CDR quedan pendientes.

**Preguntas:** ¿por qué tamaño comprimido no equivale a tamaño extraído? ¿Qué evidencia ofrece SHA-256 y cuál no? ¿Qué cambia si el procesamiento requiere convertir a PDF o imágenes? Un oráculo debe indicar qué miembros espera y qué datos se procesan, no sólo "la librería no dio error".

## Referencias

R349, R352, R354; consultar [fuentes primarias](../../docs/referencias.md).
