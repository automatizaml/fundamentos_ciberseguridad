# Lección 22 — Versionado, Object Lock, backups inmutables y recuperación

[Índice](README.md) · [Anterior](21-secretos.md) · [Siguiente](23-datos-residencia.md)

Versionado conserva distintas versiones de objetos según configuración y operaciones; borrar/overwrite puede generar versión o delete marker. No equivale a inmutabilidad ni protección contra actor con permisos de eliminar versiones o configuración. Object Lock/retention policy/WORM y legal hold son mecanismos distintos por proveedor; deben configurarse antes y con roles apropiados, modos de retención pueden tener consecuencias irreversibles durante período. AWS S3 Object Lock requiere versioning y distingue governance/compliance y hold; Azure Immutable Blob y GCS retention policy tienen semántica propia. No habilitar bloqueo real para "probar" ni borrar objetos reales.

Separa cuenta/identidad de backup de runtime: servicio productor puede escribir nueva copia y verificar estado, no borrar históricas; restaurador autorizado lee durante incidente/ensayo; custodio controla retención y claves; auditor consulta. Copia secundaria en dominio de fallo que no comparte único admin, credencial o región cuando requerido por RPO/RTO y requisitos de datos. Verifica que replicación no copie borrado/corrupción de forma perjudicial; versión no es copia independiente. Backups cifrados necesitan recuperar clave, manifiestos y metadatos. Sin restore verificado no dar por recuperable.

El fixture can_delete requiere retention-admin, hold False y now>=until; no reproduce governance override/compliance ni legal hold real. Antes de 30 deniega; a 30 permite en este modelo si no hold; después con hold deniega. No ejecutar borrado para prueba negativa. Retención debe conciliar necesidades de recuperación, auditoría, privacidad, eliminación y contrato; casos legales revisar módulo 31 y asesoría. No asumir obligación universal de años ni que WORM permite cumplir todo plazo. Documenta excepción, expiración, procedimiento de restauración aislada y retest.

## Práctica y evidencia

- [Laboratorio 19: retencion](laboratorios/19-retencion.md) · [Código](codigo/retencion.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R651, R652, R653 en el [catálogo de fuentes](../../docs/referencias.md).
