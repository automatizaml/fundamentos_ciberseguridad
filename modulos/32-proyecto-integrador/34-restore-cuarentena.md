# 34 · Restaurar sin reactivar datos ni identidades antiguas

El evento más peligroso puede ser restaurar correctamente bytes incorrectos de negocio. Ejemplo: copia a las 10:00, documento restringido a 10:05, restore a 11:00, el documento reaparece. La base también contiene sesiones válidas al momento del snapshot. El proceso restore_candidate descifra sobre autenticado y verifica ledger autenticado; usa directorio temporal privado, marca RESTORE_PENDING y revoca todas las sesiones, aplica supresiones al dominio tenant/doc, comprueba integridad/foreign keys y cadena de auditoría, publica archivo nuevo, nunca sobrescribe DB activa.

~~~mermaid
flowchart TD
 A[Copia cifrada] --> B[Verificar AEAD]
 L[Ledger autenticado actualizado] --> C[Validar ledger]
 B --> Q[Restauración aislada]
 C --> Q
 Q --> R[Revocar sesiones y restringir documentos]
 R --> V[Integridad + custodia]
 V --> P[RESTORE_PENDING]
~~~

No existe comando de «promover» candidato en aula. Readiness y autenticación devuelven 503; revisión humana posterior y pruebas adicionales están pendientes. Esto evita convertir el script en procedimiento productivo sin controles. Un ledger firmado no prueba actualidad ni completitud: almacenar ancla externa, garantizar continuidad de eventos, comparar cutoff y retención; considerar datos creados después de snapshot y derechos. Las supresiones sin doc se ignoran en candidato porque éste no contiene ese objeto; en producción reconciliar log total e índices/colas.

El test snapshot antes de supresión, restricción después, restore, verifica deleted=1, cero sesiones activas y 503. No demuestra restauración cruzada de objetos externos ni KMS.
