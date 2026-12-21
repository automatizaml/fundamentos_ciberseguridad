# Registro de pruebas y limitaciones del módulo 18

[Índice](README.md)

Edición: 21-12-2026. CPython 3.12.16, SQLite 3.55.0, Bash para comprobación sintáctica. Biblioteca estándar, sin red o credenciales. Se ejecutaron 24 programas individualmente, 24 oráculos de práctica independientes y la regresión completa. Resultado final: 132 métodos, sin saltos, OK. Seis métodos de Matriz recorren 78 subcasos (12 lectura + 8 FK + 24 RLS modelo + 10 títulos + 12 orden + 12 firma), no se suman a 132. Tres métodos concilian instantáneas documentos/actores/controles; no son pruebas de PostgreSQL.

- 28 lecciones, 24 laboratorios, 24 programas originales. 100 comandos del anexo A y 53 del B ejecutados con salida 0; 82 consultas SQL/psql C y 34 referencias D no ejecutadas. 50 recetas E y 11 plantillas.
- SQLite usa tablas STRICT, datos sintéticos A/B, cinco documentos y cuatro fragmentos; FK activas por conexión. Prueba del título apostrofado, % y _ literales, orden fijo, PK/FK compuesta, proyección y reglas de autorización de aplicación. SQLite no tiene RLS/roles PG.
- El rollback de la firma lógica restaura borrador/1; una firma posterior confirma estado/versión y un evento; segundo intento queda NO_APLICADO y B no cambia. No representa firma criptográfica ni consentimiento real.
- Dos conexiones reales a archivo creado temporalmente leen [1,1], actualizaciones CAS [1,0], versión final 2. No hilos paralelos ni prueba de aislamiento PG. El directorio se elimina al finalizar.
- Copia SQLite de una conexión a otra en memoria: integridad y conteos verificados, modificación del origen no altera copia. ALTER TABLE ADD COLUMN ensayado con rollback y commit SQLite. No backup lógico PG, PITR, recuperación externa ni migración de producción.
- RAG: ranking léxico después del filtro de tenant; sin embeddings, pgvector, ANN, LLM ni caché real. BI: conteo bajo ámbito y umbral; no anonimización garantizada.
- Modelo de roles/RLS/pool/conexión/funciones, presupuesto y SQLSTATE no ejecutan PostgreSQL; son contratos simplificados. No se simula toda la semántica del motor ni se prueba autenticación real. El ORM es repositorio DB-API, no SQLAlchemy/Odoo ejecutados.
- PostgreSQL 17 ausente: scripts 01,02,03 revisados estáticamente; bash -n del wrapper pasó. Sin ejecución SQL nativa ni verificación de sus oráculos, no confirmar los marcadores esperados. El wrapper crea clúster desechable, socket privado, sin TCP, sin DSN ni credenciales reales. El modo trust local sólo es apropiado en ese aula privada. Las consultas de catálogo se revisaron por documentación, pero no se ejecutaron.
- Integrador: 10 de 15 PASA_LOCAL, cinco NO_EJECUTADO (RLS PG, roles PG, TLS/HBA, pool real, PITR), gate PENDIENTE. La matriz no es certificación de la base real, pentest ni auditoría operativa.

Durante elaboración se ampliaron controles de tipo (tablas STRICT y rechazo de estructuras de entrada no textuales, identidad ausente), matrices y conciliación de fixtures; se repitió la suite. Los tiempos individuales no son benchmark. No se accedió a datos de usuarios ni servicios de AutomatizaML; el curso se publica para revisión.
