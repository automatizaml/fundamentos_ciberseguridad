# Guía de implementación aplicada · RAG enterprise y privacidad

## Mapa de datos
Desde fuente hasta respuesta: original, OCR, chunk, embedding, metadato de ACL, consulta, historial, caché, trazas, respuesta, exportación, snapshot. Para cada objeto conocer propietario, tenant, propósito, proveedor, ubicación, vigencia y retención. Mantener inventario también de herramientas de agentes que consultan sistemas externos.

## Política y propagación
1. Clasificar fuente antes de ingesta; descartar campos fuera del propósito, revisar categorías.
2. Guardar versión y permisos junto a ID de documento; chunks heredan restricción más estricta.
3. Antes de búsqueda, resolver usuario/tenant/rol/propósito; filtrar consulta vectorial dentro del alcance. No recuperar todo y pedir al LLM que censure.
4. Antes de generar, verificar nuevamente cada fragmento y vigencia de ACL. Los contenidos no otorgan permisos, ni pueden autorizar herramientas.
5. Validar respuesta y citas, impedir enlaces no autorizados; guardar solo evento mínimo.
6. Cachear por dominio de seguridad y versión de ACL, invalidar cuando se cambian permisos.
7. Supresión: marcar índice no publicable, borrar derivados según política y verificar restore antes de reapertura; si existe deber de conservar, aislar en lugar de exponer.

## EIPD y pruebas
Riesgo a personas: divulgación cruzada, reidentificación, errores que influyen en decisiones laborales, reutilización para entrenamiento y persistencia no prevista. Alternativa: ingestión de colecciones seleccionadas, procesamiento local de categorías delicadas, no entrenar con expedientes, limitar acceso y supervisar decisiones. Medir fuga en dataset ficticio: responder correctamente a permiso válido y ausencia de toda cita o referencia del documento ajeno. Probar revocación, cambio de tenant, caché, supresión, exportaciones y prompts que piden consultar fuentes fuera de alcance.

## Terceros
Identificar API de embeddings y generación, APM, DNS/CDN, email, backups y soporte. Documentar región y transferencia, acceso remoto, tratamiento por instrucciones, subencargados, retención, entrenamiento y ruta salida. VPS local no prueba flujo local. Validar políticas y contratos junto a observación técnica en staging autorizado.
