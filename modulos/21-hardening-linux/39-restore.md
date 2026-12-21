# 39. Backups verificables: consistencia, restauración y RPO/RTO

[Índice](README.md) · [Anterior](38-integridad.md) · [Siguiente](40-bloqueos.md)

Un respaldo no se considera útil para continuidad hasta demostrar restauración. RPO es la pérdida temporal máxima tolerable de datos; RTO, el tiempo de recuperación objetivo. Si respaldas cada 6 h sin incremental, y el último respaldo completo fue a las 06:00 y la falla ocurre a las 11:45, se arriesgan 5 h 45 min de datos (sin otras fuentes). Para RPO de 15 min se requiere una estrategia distinta, incluida capacidad de recuperar logs transaccionales si la base lo soporta. Un RTO de 60 min con 90 GB a 50 MB/s teóricos consume ~30 min solo en transferencia decimal; deja presupuesto para aprovisionar, verificar, restaurar, arrancar, migrar y validar. Mide toda la ruta, no solo descarga.

En Odoo deben coordinarse DB y filestore/adjuntos; copiar uno a las 03:00 y otro a las 04:00 puede dejar referencias huérfanas. PostgreSQL tiene herramientas de respaldo y recuperación consistentes (módulo 18); copiar archivos vivos de su directorio no equivale a un respaldo correcto. Para Deepquery separa documentos fuente, metadatos ACL/tenant, índices reproducibles, versiones de embeddings y parámetros; reconstruir índices puede tomar más que restaurarlos. Firmatraza necesita además preservar cadena de evidencia, hashes y eventos de firma con consistencia. La política de llaves para desencriptar backups es parte de recuperación: si la única clave se perdió con el servidor, el archivo cifrado no es utilizable.

El ejemplo tar crea exactamente dos miembros regulares con nombres predefinidos, una cuota total de 20 KiB y cuota por miembro de 128 bytes; revisa conjunto, tipo, duplicados, tamaños y contenido exacto antes de escribir en destino privado vacío. No usa extractall ni extrae material desconocido. Este patrón prueba un contrato de fixture cerrado, no un extractor genérico seguro para archivos de terceros. La restauración usa creación exclusiva y compara SHA-256. No sobrescribe datos del host. En un sistema real, la validación debe además cubrir metadatos, permisos, cifrado, procedencia, retención e integridad de aplicación. Ensaya en una red aislada para evitar conexiones a correo, pagos, webhooks y bases productivas.

## Práctica y comprobación

Realiza el [laboratorio 35](laboratorios/35-respaldo.md) con [código original](codigo/respaldo.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R506, R508, R507 en [referencias](../../docs/referencias.md).
