# 44. Caso Deepquery: RAG, indexador, vector store, egreso e IA

[Índice](README.md) · [Anterior](43-firmatraza.md) · [Siguiente](45-odoo.md)

**Objetivo observable:** explicar el mecanismo y sus límites; tupla exacta servicio, destino simbólico y puerto.

~~~text
Internet -> Nginx -> API RAG (front)
                      -> metadata DB (datos)
                      -> retriever (retrieval) -> vector store
upload -> quarantena -> indexador (jobs/indices)
                      -> storage autorizado
LLM connector -> destino aprobado y cuota
admin y backup por vía independiente
~~~
Cada servicio tiene función e identidad mínima. No exponer directamente vector DB, Redis o PostgreSQL al público. El retriever debe autorizar colección/documentos por tenant antes de ranking; los caches y memoria requieren claves de contexto; ni red interna ni Docker proporciona estos controles (módulo 20). El indexador analiza PDFs, Office y texto de origen variable; aislar y limitar, sin mount de todo host ni credencial registry/daemon. Las herramientas de agentes necesitan política independiente, autorización y efectos acotados, no control directo del socket Docker. Para un LLM externo, define egress autorizado, protección de datos, autenticación, rate y presupuestos; no dar token global a todos los containers.

Ejemplo VPS 8 GiB: reserva 1,5 GiB para host/proxy/telemetría; API 1 GiB, indexador 2 GiB, DB 1,5 GiB, vector 1,5 GiB, margen 0,5 GiB nominal; evaluar picos, page cache y concurrencia. Un modelo local con GPU/RAM puede exceder totalmente este presupuesto; no asignar dispositivos privilegiados por conveniencia. Escala trabajos con cola y backpressure; memoria y CPU no limitan costo API externo; medir tokens, tasa y retries. Para backup, documento y ACL son fuentes de verdad; el índice puede reconstruirse si versión de embedding y pipeline se conservan y RTO lo permite. Si no, respalda índice coherente según herramienta. RAG no envía datos reales durante pruebas. Egreso.py y red.py modelan decisiones, no crean red.

## Consolidación práctica

Realiza el [laboratorio 13](laboratorios/13-egreso.md) con [código original](codigo/egreso.py). DB no tiene salida al proveedor; otro puerto/actor no está autorizado. No resuelve DNS. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R517, R546, R560, en [referencias](../../docs/referencias.md).
