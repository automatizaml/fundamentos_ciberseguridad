# 33 · Backup consistente, WAL y cifrado de copias

Copiar archivo SQLite vivo con herramientas de archivos puede omitir cambios en WAL o crear estado inconsistente; usar SQLite Backup API desde conexión de sólo lectura para snapshot consistente. El método backup genera archivo temporal privado, verifica PRAGMA integrity_check, limita a 16 MiB de aula, sella con AES-GCM y llave separada de documento, escribe destino con creación exclusiva 0600. Se devuelve tamaño y SHA-256 del sobre, no contenido.

La copia sigue siendo dato: ciphertext de producción requiere control de acceso, retención, destino independiente, autenticación y pruebas de recuperación. Copiar backup al mismo host no protege incendio, ransomware administrador o pérdida del proveedor. Planificar al menos más de una copia, otra ubicación y protección contra modificación según riesgo; evitar llaves de recuperación sólo en el host de origen.

RPO objetivo depende de frecuencia real y recuperación: último checkpoint usable, no cron que dice «éxito». RTO incluye declarar, provisionar, restaurar keys/DB/objetos/índice, reconciliar, probar y decidir reapertura. Una copia no es un DR. El laboratorio no mide rendimiento ni PITR PostgreSQL: ofrece SQLite real y modelo de referencia. Para PG usar backup lógico/physical/WAL y PITR según objetivos, probar base backup+WAL y consistencia con object storage, no usar el backup SQLite para PG.

Prueba: modificar un byte de archivo sellado, restauración rechaza tag y no crea candidato. Destino existente siempre rechazado.
