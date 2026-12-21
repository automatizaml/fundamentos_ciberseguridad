# 17.02 — Activos, clasificación y recorrido del dato

[Índice](README.md) · [Laboratorio B](laboratorios/B-datos.md)

**Objetivo:** distinguir activos, metadatos y derivados y justificar la minimización por finalidad.

En una aplicación de nómina, un contrato firmado, su identificador, estado de aprobación, contenido, destinatarios, evidencia y referencias a claves no tienen la misma sensibilidad. Un resultado de extracción o un embedding puede preservar información acerca del documento; que no sea el original no lo vuelve automáticamente público. Un log que incluye fragmentos de entrada puede ampliar el acceso a información más allá del diseño.

El inventario incluye datos en reposo (DB, cache, backup, registro), en tránsito (flujos) y durante procesamiento (memoria y resultados). Para cada campo declara propietario, tenant, clasificación, finalidad, origen, destino, tiempo de retención y procedimiento de eliminación/recuperación. Estas decisiones son técnicas de aula, no una clasificación jurídica.

## Regla de transferencia

datos.py usa cuatro niveles ordinales: público, interno, confidencial, restringido. Un campo solo puede seleccionarse si el contexto tenant coincide, la finalidad pertenece a su conjunto autorizado y el nivel no excede el techo del destinatario. La elección de prohibir incluso la transferencia de un campo público entre tenants es conservadora para este modelo de documento: no se afirma que sea una política universal. Una API pública separada tendría sus propios recursos y autorización.

| Campo | Nivel de aula | Finalidad |
|---|---|---|
| id, estado | interno | vista, auditoría |
| título | confidencial | vista |
| cuerpo | restringido | lectura |
| referencia_clave | restringido | operación |

Así, vista con techo confidencial recibe id, estado y título; auditoría con techo interno recibe id y estado; el destino B no recibe campos de A. La selección se hace por lista de propiedades y política, no por serializar un registro y eliminar dos campos conocidos. Al incorporarse un campo nuevo de contenido, el DTO existente no debería crecer silenciosamente.

La etiqueta y el techo necesitan fuente confiable: una cadena arbitraria enviada por el cliente no debe permitirle autoasignarse nivel ni finalidad. El modelo no implementa etiquetado dinámico, control de lectura del repositorio ni consentimiento. La selección de campos es una capa adicional al control por recurso. Un usuario autorizado a leer un id no adquiere por ello permiso a leer todas las columnas.

## Recorrido de RAG y documentos

En un RAG ficticio identifica nombre y tenant en la ingesta, fuente del archivo, chunks, índice, consulta y resultado. Mantén vínculo con el recurso y permisos cuando se indexa y cuando se recupera; reevalúa permisos vigentes antes de entregar contexto. Si se envía un fragmento a un procesador externo surge otro flujo que debe evaluarse por finalidad, alcance y política. No enviar datos reales para practicar. Una respuesta generada, sus citas, caché y registros son nuevos activos. Un agente no hereda automáticamente la autoridad de todos los usuarios de un tenant: cada herramienta requiere alcance propio.

**Actividad:** amplía la tabla de clasificación de datos para un reporte de remuneraciones sintético. Define el conjunto mínimo para vista, cálculo, auditoría y soporte, explica por qué "interno" no significa público. Referencias R273, R276, R280.
