# Runbook 04 · Copia y restore en cuarentena (SQLite)

**Sólo DB de aula .lab32/lab.db.** Ejecutar después del init manual y uso de API. El método de snapshot se probó localmente con temp. Los comandos manuales siguientes crean archivos propios; nombre de destino no existente y sin path ajeno. No reemplazar DB en uso.

~~~bash
python -m app.cli audit
python -m app.cli backup snapshot-01.enc
python -m app.cli ledger ledger-01.json
python -m app.cli restore snapshot-01.enc ledger-01.json candidate-01.db
~~~

Para simular reaparición con oráculo, preferir test_restore_quarantine de suite: copia antes de supresión, ledger después de supresión, restaura candidato, comprueba restricción y revocación. La secuencia manual anterior no necesariamente contiene cambio posterior a copia.

**Interpretación:** archivo snapshot sellado, hash/tamaño; el ledger está autenticado, su frescura/completitud debe probarse aparte. Resultado RESTORE_PENDING, no habilitado. Candidato nunca reemplaza activo. Tag alterado o ledger inválido rechazan, destino existente falla. No utilizar CLI con DB PG. Conservar copia, ledger, ancla y llaves en dominios de fallo distintos en arquitectura real, no publicar.
 
En DR real: declarar incidente, preservar fuente y estado, confirmar RPO, preparar host limpio y permisos, restaurar KMS/DB/objetos/índice, reconciliar supresión/ACL, revocar sesiones y cambiar credenciales según análisis, pruebas funcionales e integridad, informe de limitaciones, aprobación humana. Este curso no incluye comando para marcar candidato listo. Ver [capítulo 34](../34-restore-cuarentena.md).
