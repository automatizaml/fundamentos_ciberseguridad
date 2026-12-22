# Lección 07 — Minimización, pseudonimización, redacción y protección de consultas

[Índice](README.md) · [Anterior](06-syslog.md) · [Siguiente](08-archivos.md)

## Desarrollo técnico

La observabilidad puede convertirse en segunda DB con contactos, documentos, salarios y tokens menos protegida que original. Antes de emitir clasifica por propósito: tipo de error, estado, duración, ID opaco útiles; Authorization, Cookie, JWT, contenido, prompts, cuerpos, URL query y SQL con valores no copiar sin necesidad y tratamiento. Regex de secretos no garantía: nombres alternativos, encoding, multilinea o texto inesperado. Preferir selección positiva de campos y valores cerrados.

redaccion.py valida contrato y emite esquema minimizado. HMAC de actor en contexto tenant evita comparación trivial entre tenants; misma clave correlaciona. Truncamiento 96 bits decisión aula, no anonimización. Clave/diccionario pueden reidentificar; rotar con plan de comparabilidad, no publicar claves/pseudónimos reales. No HMAC de identificadores baja entropía sin clave independiente. No perder investigación autorizada: custodia, acceso temporal y registro consultas. Trace ID también une conjuntos sensibles. Metadata alta cardinalidad limitar, no indexar automáticamente. Integridad no es confidencialidad: cifrado, RBAC, red, conservación y disposición según obligaciones vigentes. No afirmar cumplimiento legal por pseudonimización. Código claves efímeras, no DLP.

## Práctica y evidencia

- [Laboratorio 06: redaccion](laboratorios/06-redaccion.md) · [Código](codigo/redaccion.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R692, R696, R755 en el [catálogo de fuentes](../../docs/referencias.md).
