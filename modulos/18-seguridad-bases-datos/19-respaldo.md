# 18.19 — Cifrado, copias, restauración, WAL y Point-In-Time Recovery

[Índice](README.md) · [Laboratorio S](laboratorios/S-respaldo.md) · [Código](codigo/respaldo.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio S.

## Continuidad y confidencialidad tienen que convivir

Un backup es una copia de datos sensibles, potencialmente más amplia que cualquier tenant. Cifrar transporte y almacenamiento, separar acceso a copias y llaves, inventariar ubicaciones, proteger borrado accidental o intencional y comprobar retención. Cifrado a nivel de volumen protege ciertos escenarios de acceso a disco fuera de funcionamiento, no una consulta autorizada por una cuenta comprometida. Cifrado de campo o aplicación reduce algunos tipos de acceso, pero complica búsqueda, indexación, rotación y recuperación. No guardar claves junto a datos cifrados bajo la misma frontera; usar esquema y versión de claves con gestión independiente. No emplear hash de baja entropía como sustituto de cifrado. Reusar la arquitectura criptográfica del módulo 10.

PostgreSQL: pg_dump genera respaldo lógico consistente de una base, apropiado para transferencia o restauración lógica; no incluye por sí solo roles y tablespaces globales. Formato custom permite pg_restore selectivo, pero dependencias, datos, grants y políticas deben comprobarse. Un dump lógico puede exigir privilegios para evitar omisión por RLS. La opción de habilitar row security en pg_dump responde a un respaldo intencionadamente acotado, no a un backup completo; verificar explícitamente alcance y no reutilizar una cuenta de backup poderosa para API. pg_dump no es una réplica ni un sustituto de PITR. El restore de dump puede ejecutar código/DDL: aceptar sólo copia de confianza revisada y restaurar en clúster desechable antes de producción.

Un backup físico consistente más secuencia continua de WAL archivado permite recuperación a un punto objetivo (PITR) dentro de la cobertura. Restaurar archivos sueltos de un cluster en ejecución no garantiza consistencia. Base backup, WAL, configuración, roles, extensiones y claves requieren un inventario y procedimiento. Réplica de alta disponibilidad puede replicar un borrado, corrupción lógica o cambio de permisos; no sustituye copias históricas. Definir RPO (pérdida tolerable) y RTO (tiempo de recuperación) distintos; medir desde detección hasta servicio validado, no hasta que termina copiar archivos.

En tabla compartida, restaurar una empresa requiere considerar todas las dependencias de tenant: documentos, fragmentos, eventos, objetos externos, claves y referencias. Restaurar primero un clúster aislado, verificar punto objetivo y constraints, diseñar extracción autorizada y conciliación para no sobrescribir otros clientes. Nunca restaurar todo encima de producción por la pérdida de una fila. Controlar reanudación de jobs y duplicación de efectos externos.

La práctica usa backup de SQLite de memoria a otra conexión y valida integrity_check, foreign_key_check, filas por tenant y valor de título. Modifica origen y constata que la copia no cambia. Es una restauración lógica propia de aula, no un dump PG, no PITR y no prueba backups cifrados o remotos. Para Firmatraza, una prueba operativa debe añadir comprobación criptográfica de artefactos y posibilidad de recuperar llaves bajo autorización; para Deepquery, regeneración/consistencia de vectores y permisos. Probar periodicidad declarada, no sólo existencia de archivos .bak o .dump.

## Referencias

R310, R322, R323; consultar [fuentes primarias y versiones](../../docs/referencias.md).
