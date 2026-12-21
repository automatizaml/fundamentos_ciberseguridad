# Lección 20 — KMS, HSM, jerarquía de claves, permisos y rotación

[Índice](README.md) · [Anterior](19-cifrado.md) · [Siguiente](21-secretos.md)

KMS gestiona claves y operaciones criptográficas mediante API, política y auditoría. HSM ofrece frontera hardware según producto y validación; no suponer que cualquier servicio KMS satisface un requisito HSM/certificación específica. Customer-managed keys permiten políticas y ciclo de vida controlado, pero su valor de seguridad depende de quién puede usar/administrar/otorgar permisos, y de la continuidad al restaurar. BYOK/external key store agregan responsabilidades y dependencias; una clave no disponible significa dato no disponible. Revisa ubicación/replicación, tolerancia a fallas, backup/restore de claves y permisos de servicio.

Separación: key-admin configura/rota según política, workload usa Encrypt/Decrypt acotado a contexto/recurso, auditor describe metadata, custodio aprueba cambios críticos. No siempre es posible separar de manera absoluta si admin puede cambiar key policy y otorgarse derecho; usa límites jerárquicos, aprobación y auditoría. En AWS KMS key policy es esencial y puede usar grants, identity policy y encryption context; Azure Key Vault y GCP Cloud KMS usan modelos propios. Distingue rotation de key material manteniendo key ID/version antigua usable, crear nueva clave, rewrap de DEK y re-encrypt de datos. La destrucción/desactivación debe planearse con retención y recuperación. No destruir claves por ahorrar un costo.

El programa llaves.py evalúa actor/action/status, y modelo de destroy exige disabled, dos approvals nominales distintas, recoverable y ventana. Es modelo de gobernanza, no orden para borrar clave. El sobre local demuestra rewrap: ciphertext de documento no cambia, nueva KEK descifra wrapped DEK, antigua no puede abrir nuevo wrap. La antigua aún podría abrir copia previa, por lo tanto la rotación no elimina histórico ni compromiso. Para continuidad Firmatraza, preserva llaves necesarias para versiones y evidencia; firma digital de imagen y firma de documento son propósitos separados.

## Práctica y evidencia

- [Laboratorio 17: llaves](laboratorios/17-llaves.md) · [Código](codigo/llaves.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R643, R646, R647 en el [catálogo de fuentes](../../docs/referencias.md).
