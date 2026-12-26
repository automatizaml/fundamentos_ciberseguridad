# 26. Auditoría de continuidad y restauración

[Índice](README.md)

**Objetivo: probar snapshot y diferenciar integridad de servicio.**

## Desarrollo

RPO/RTO objetivos; job exitoso no acredita restore. Catálogo, version, dominio independiente, integridad, acceso a llave, destino limpio, datos exactos, pruebas negativas y owner. Revisar M27–28. El backup_contract crea dos archivos SQLite nuevos bajo temporal, tabla con dos filas; realiza backup, añade tercera al origen, compara destino con expected, integrity_check ok. Resultado 2 esperadas,2 restauradas,3 posteriores origen. No prueba PG, SQL Server, RLS, restore SaaS o backup independiente.

Criteria C-03 restore query/integrity PASS de caso local, C-04 source restore PASS pero independencia NOT_RUN → PARTIAL. No duplicar evidencia: misma restore puede responder integridad y coincidencia puntual, pero no independencia o periodicidad. En caso real probar datos negocio y consistencia de conjunto DB/objetos, y medir RPO/RTO hasta aceptación.

## Práctica y referencias

Ejercicio: justificar por qué origin3 y backup2 pueden ser correctos. Diseñar prueba por compañía de Softland o tenant Firmatraza sin tocar producción. Referencia NIST 800-184; SQLite Backup API y M27.

[Fuentes oficiales](referencia/fuentes.md).
