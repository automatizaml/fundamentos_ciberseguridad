# Runbook 07 · Custodia y rotación de claves

El aula genera data keys, audit, backup, ledger y limiter distintas. La prueba rota data key de k1 a k2 en memoria y demuestra que versión vieja se descifra por kid. No modificar keyring persistente manualmente durante operación ni publicar valores.

En un diseño real: inventario por dominio/tenant, dueño y propósito, KMS, acceso limitado por identidad de servicio, logs de uso, expiración, recuperación con control dual si corresponde, revocación y respuesta a compromiso. Llaves de firma release separadas de llaves SaaS. Mantener claves antiguas sólo durante retención necesaria y probar copia anterior; no borrar por error tras cambiar active. Plan de recifrado usa transacción, AAD y validación de digest; probar fallo intermedio y reanudación.

Compromiso sospechado: contener acceso, preservar evidencia, evaluar dominio de claves, coordinar nueva llave y recifrado según riesgo, actualizar despliegue y revocar credenciales, estudiar comunicación y riesgo residual; no destruir evidencia. El CLI no ofrece rotación persistente porque requiere custodia, concurrencia y gestión de backups real. Registrar plan y retest.
