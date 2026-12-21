# 16.14 — Restauración: comprobar que un cambio es recuperable

[Índice](README.md) · [Laboratorio M](laboratorios/M-restauracion.md)

**Objetivo:** distinguir respaldo creado, respaldo legible y recuperación lógica comprobada.

Una corrección puede fallar, requerir reversión o introducir un nuevo defecto. La continuidad no se deduce de tener un archivo llamado backup. El procedimiento de recuperación debe identificar revisión de esquema, estado que se desea restaurar, alcance, pruebas de integridad y responsables. Para este laboratorio dos conexiones SQLite independientes en memoria representan origen y copia. No se abre ni se modifica un servidor o una base en disco.

La API backup de SQLite copia el contenido de una conexión a otra. A partir de una DB de aula con tres documentos, obtenemos una copia, verificamos integrity_check y foreign_key_check, registramos una huella lógica de filas ordenadas, hacemos un cambio inocuo al origen y comprobamos que la copia conserva los valores previos e independencia respecto del origen.

integrity_check verifica consistencia física/estructural según las comprobaciones que SQLite realiza, no todos los invariantes de negocio. foreign_key_check detecta violaciones de claves foráneas; activar foreign_keys en una conexión sirve para futuras operaciones, no demuestra que ningún dato histórico sea inválido. Por eso se hacen ambas consultas y además se compara estado lógico y condición multitenant de aula.

## RPO y RTO

RPO expresa el objetivo de pérdida de datos tolerable en tiempo, RTO el objetivo temporal para recuperar servicio. No son automáticamente la antigüedad del último backup o la duración de la copia. Si respaldamos cada hora pero el respaldo válido anterior tiene tres horas, el punto recuperable efectivo puede ser peor. Si restaurar la DB toma dos minutos pero verificar dependencias, identidad y tráfico toma otros cuarenta, el tiempo real de recuperación es distinto.

En esta práctica no se mide RPO/RTO operativo; el tiempo de ejecución de un modelo en memoria no representa una restauración de producción. No se prueban archivos, WAL, cifrado, rotación, almacenamiento remoto, red ni recuperación de un SaaS completo. La comparación del estado lógico prueba solo el conjunto de filas especificado.

## Reversión de código y datos

Revertir la versión de la aplicación no siempre revierte una migración de esquema. Un cambio puede ser incompatible con lectores antiguos; planificar compatibilidad, despliegue escalonado y recuperación de datos antes de modificar. Para cambios de estructura, distinguir migraciones aditivas y destructivas; comprobar que la revisión anterior lee el esquema intermedio o diseñar una recuperación distinta. No copiar bases activas directamente sin procedimiento apropiado del motor.

**Actividad:** comprueba que un cambio en la copia no modifica el original. Explica qué condición adicional se requiere para respaldos de PostgreSQL o SQL Server, y por qué el caso de memoria no certifica un procedimiento externo.

Referencias: R251, R262, R269.
