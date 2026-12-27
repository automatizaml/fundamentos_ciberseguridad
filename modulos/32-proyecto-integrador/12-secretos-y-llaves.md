# 12 · Secretos, llaves y ciclo de vida

Los secretos no pertenecen a Git, Dockerfile, arguments de build, body de logs, chat o URL. El CLI genera credenciales aleatorias de fixture y archivo separado, y keyring 0600 con llaves distintas para cifrado, auditoría, backup, ledger y limitador. El programa evita imprimir valores. Un .gitignore reduce errores accidentales, no elimina secretos ya versionados; si ocurre exposición real, contener, revocar, sustituir, evaluar alcance y limpiar historial conforme proceso.

En producto, separar almacenamiento DB y llaves mediante secret manager/KMS, roles de máquina y auditoría. La llave de datos (DEK) puede ser por tenant y versión; una KEK envuelve, rota y controla acceso. El aula usa llaves de proceso únicas por versión, no KMS ni aislamiento criptográfico por tenant. El AAD vincula tenant/objeto/versión, pero una llave comprometida afecta todo su dominio. No confundir AAD con autorización.

Rotación: generar nueva llave id, activar sólo para nuevas escrituras, mantener antiguas mientras existan versiones recuperables, planificar recifrado con validación y transacciones, retirar sólo tras probar backups y retención. Si se pierde una llave, ciphertext puede resultar irrecuperable: plan independiente de backup de KMS/llaves. Nunca guardar backup cifrado exclusivamente junto a su llave en el mismo host.

[Laboratorio](laboratorios/L12-rotacion.md): nueva versión usa k2 y lectura antigua usa k1; cambiar AAD o ciphertext falla. No demuestra recuperación de KMS.
