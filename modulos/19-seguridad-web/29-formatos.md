# 19.29 — Profundización documental: PDF, XML, imágenes, Office y vista previa

[Índice](README.md) · [Plantillas](README.md#plantillas) · [Integrador](laboratorios/L28-integrador.md).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Las aplicaciones de firma y RAG rara vez procesan solamente texto. PDF contiene objetos, streams, fuentes, imágenes, anotaciones y potencialmente elementos interactivos. Su validez como archivo no implica que el contenido sea pasivo. Revisar parser/biblioteca, versión, opciones para referencias externas, ejecución de acciones, formularios/adjuntos y restricciones de memoria/CPU. No enviar documentos privados a terceros para "escanear" sin autorización ni fundamento contractual. Un parser que produce texto puede ignorar o interpretar contenidos de modo distinto del visor final; la evidencia de extracción no acredita seguridad de apertura, integridad de firma ni semántica de documento.

El XML presenta riesgos propios relacionados con entidades, DTD, resolución de referencias y expansión de recursos. En parsers que procesan XML no confiable, deshabilitar DTD/entidades externas y acceso de red/archivos según API del parser, aplicar límites de tamaño/profundidad y elegir versiones mantenidas. No multiplicar ejemplos de payload ni probar entidades sobre el host. Seleccionar parser y configuración que no permitan lecturas o solicitudes implícitas, verificar por pruebas sintéticas de aceptación/rechazo bajo entorno aislado. Para formatos Office que usan ZIP y XML, se combinan presupuestos de contenedor y parser; la validación de ZIP no cubre todas las relaciones del documento. No permitir macros o ejecución de componentes no necesarios. 

Para imágenes: dimensiones, número de píxeles, frames, metadatos, formatos y decoder pueden consumir recursos aun si el archivo es pequeño. Definir límites de píxeles/memoria antes de decodificar según biblioteca; rechazar formatos innecesarios. Re-encoding puede reducir determinados metadatos/formatos activos y producir preview derivado, no prueba de ausencia de vulnerabilidad del decoder. SVG es markup XML potencialmente activo: no ofrecerlo como HTML/imagen en el origen de aplicación sin política específica; formato raster de preview puede ser una alternativa si procesamiento se aísla y verifica. La transformación cambia bytes y puede modificar evidencia. En Firmatraza, conservar original firmado y registro de digest; generar vista previa distinta con su propio hash y acceso. No confundir CDR con validación de firma electrónica ni borrar evidencia original sin política.

| Etapa | Evidencia mínima |
|---|---|
| Ingreso | Tipo permitido, bytes, digest, actor/tenant |
| Revisión | Parser, versión, política, decisión vinculada al digest |
| Transformación | Identidad de original/derivado, operación, aislamiento y límites |
| Publicación | ACL actual, estado, representación y mecanismo de entrega |
| Recuperación | Backup/restore de metadatos y objetos, verificación de integridad |

Todos los parsers/AV/CDR productivos quedan como diseño en esta lección. ZIP de aula es fijo sin compresión, carga sólo texto UTF-8, no se ejecutan PDF/XML/Office/imágenes. El siguiente paso es un laboratorio separado con biblioteca y versiones seleccionadas, archivos sintéticos inocuos, sin permisos de host/egreso, y oráculos de recurso/estado; no se introduce material ofensivo.

## Referencias

R349, R354, R355, R375; consultar [fuentes primarias](../../docs/referencias.md).
