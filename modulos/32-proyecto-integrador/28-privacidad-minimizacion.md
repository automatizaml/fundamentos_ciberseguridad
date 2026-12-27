# 28 · Privacidad por diseño y ciclo de vida

Una aplicación puede cumplir controles técnicos y aún tratar datos sin finalidad legítima. Inventariar responsable/encargado, propósito, fuente, categoría, destinatarios, retención y versión jurídica. El módulo 31 explica obligaciones chilenas y reforma prevista al 15-10-2027 al corte; revisar fecha real y nuevas modificaciones. No usar reglas de aula para aprobar licitud.

La API limita propósito a hr/operations, texto de prueba y exposición DTO. Logs y métricas no incluyen texto/tokens/query. El artefacto de recuperación sólo retorna referencias autorizadas. Los digests, IDs, actor y auditoría también podrían ser datos personales en producto y necesitan control y retención. Separar clasificación de archivo y finalidad, no meter datos sensibles en un campo libre sin proceso legal.

Supresión en aula significa deleted=1, registro de supresión y ausencia en GET/lista/retrieve. No elimina bytes, versiones, auditoría ni backups; **no** demuestra anonimización, derecho de supresión cumplido o borrado físico. En real evaluar conservación legal, hold, derechos de terceros, eliminación de derivados/objetos/índice, traslados a encargados, evidencia de purga y restore. El ledger debe ser mínimo, protegido, actualizado e independiente del backup. RPO de privacidad exige reconciliarlo antes de habilitar servicio.

Prueba: restringir documento después de snapshot y verificar restore candidate marca restricción. Si ledger es viejo, firmado correctamente pero incompleto, podría no saber de la restricción: exigir control de frescura y revisión humana.
