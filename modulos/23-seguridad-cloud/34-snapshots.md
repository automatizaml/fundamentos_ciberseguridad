# Lección 34 — Snapshots, imágenes, backups, cifrado de discos y borrado

[Índice](README.md) · [Anterior](33-restore-db.md) · [Siguiente](35-costos.md)

Snapshot captura estado de volumen conforme al mecanismo del proveedor; puede ser crash-consistent (similar a pérdida brusca) o application-consistent con coordinación, según servicio. No supone consistencia simultánea de varios discos ni base de datos. Imagen VM captura rootfs/config según producto, no necesariamente volúmenes externos o datos vivos. Backup gestionado puede añadir retención, copias cross-account/region, restauración y controles; verifica cobertura y RPO/RTO. Cifrado de volumen y snapshot depende de tipo de clave y permisos; copiar/compartir snapshot puede otorgar acceso al contenido, incluso si cifrado. No convertir copia a pública. Eliminar una instancia puede eliminar volumen según delete-on-termination o configuración; distinguir lifecycle.

Caso: VPS Softland/Odoo con disco DB, disco adjuntos y boot. Snapshot único de boot no contiene DB; snapshots separados a horarios distintos pueden ser incoherentes. Un backup lógico, manifiesto de adjuntos y recuperación ensayada puede ser más apropiado que confiar solo en snapshot. Si almacenamiento de provider está caído, snapshot en mismo dominio puede no servir; export/copia en dominio aprobado. Revisa permisos de lectura/restore y custodia clave. Si necesitas eliminación de datos según contrato, consulta semántica de snapshot/backup y retención, no asumir borrar VM borra réplicas.

Para migrar VPS, plan paso a paso conceptual: inventario de volúmenes, versiones/packages, export consistente, destino compatible y aislado, verificación de SHA/DB/aplicación, corte autorizado, rollback y retención antigua controlada. No desmontar discos, copiar bases vivas ni borrar orígenes en este curso. Modelo retención ilustra criterio de borrado ficticio, no contrato de snapshot.

## Práctica y evidencia

- [Laboratorio 19: retencion](laboratorios/19-retencion.md) · [Código](codigo/retencion.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R682, R683, R684 en el [catálogo de fuentes](../../docs/referencias.md).
