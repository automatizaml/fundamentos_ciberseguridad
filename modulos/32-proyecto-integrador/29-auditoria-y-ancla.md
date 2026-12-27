# 29 · Auditoría transaccional y evidencia de integridad

El registro por tenant incluye seq, momento, actor ficticio, tipo de evento, objeto y hash previo. El HMAC de lista canónica se calcula con llave de auditoría distinta. En transacción, evento se agrega junto con acto; secuencia y hash enlazan. Verificador recomputa cadena y compara valores. Alterar registro provoca fallo en prueba; un fallo en mutación revierte transacción y su evento.

Una cadena local no demuestra completitud: quien controla DB y llave puede reescribir; incluso sin llave puede truncar sufijo, dejando cadena válida hasta último registro. Por eso conservar periódicamente ancla (tenant, seq, hash, fecha, origen, versión) fuera del dominio de falla, en repositorio append-only/servicio de tiempo adecuado, con roles separados. El verificador retorna anclas observadas, no prueba ancla independiente; no se comunica con TSA. SHA/HMAC no prueban identidad humana o legalidad.

Read/list/retrieve autorizados se auditan sin contenido; fallos genéricos se observan por métricas agregadas, no se registra en DB cada evento negativo. En producción definir taxonomy de eventos y exportación a SIEM protegido; necesidad de contexto mínimo para incidente y privacidad. No publicar cambios o anclas asociadas a personas sin autorización.

Prueba: modificar event de fila de fixture, audit_check falla. Comparar ancla antes/después de truncamiento conceptual; demostrar que HMAC no resuelve por sí solo custodia.
