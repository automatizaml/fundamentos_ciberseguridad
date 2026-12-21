# Glosario técnico

| Término | Interpretación |
|---|---|
| ABI | Contrato binario entre programa y plataforma |
| DAC | Control discrecional de acceso basado en identidades y permisos |
| MAC | Control obligatorio de acceso según política |
| ACL | Lista de derechos adicionales por sujeto; mask limita clase |
| auid | Identidad de login registrada por audit cuando existe |
| Capability | Fracción de privilegio Linux, con conjuntos distintos |
| cgroup | Agrupación jerárquica para control/medición de recursos |
| namespace | Vista aislada de un recurso del kernel |
| UID/EUID | Identidad numérica real/efectiva |
| GID | Identidad de grupo |
| umask | Máscara de creación, no chmod retroactivo |
| inode | Objeto filesystem con metadatos y referenciado por nombres |
| sticky bit | Restricción adicional para borrar/renombrar en directorio |
| setgid | Bit con semántica de grupo dependiente del objeto |
| TOCTOU | Carrera entre comprobar y utilizar |
| fd | Descriptor abierto hacia recurso |
| flock | Bloqueo cooperativo local |
| fsync | Solicitud de persistencia según contrato del sistema |
| NNP | NoNewPrivileges: evita ganar privilegios por exec |
| seccomp | Restricción de llamadas al sistema |
| PAM | Pila de módulos de autenticación/cuenta/sesión/contraseña |
| NSS | Resolución de identidades y otros nombres |
| Host key | Identidad criptográfica del servidor SSH |
| Agent forwarding | Acceso delegado a agente; canal de alto impacto |
| Match | Sección contextual del archivo SSH |
| sudoers | Política de delegación de sudo |
| Unit | Objeto administrado por systemd |
| Drop-in | Fragmento adicional de configuración de unit |
| Socket activation | Manager escucha y activa servicio según diseño |
| Restart limit | Límite para impedir ciclo de reinicios sin control |
| OOM | Situación de memoria agotada |
| LSM | Linux Security Modules |
| AppArmor | LSM basado en perfiles/política |
| sysctl | Lectura/configuración de parámetros del kernel |
| Backport | Aplicación de corrección a rama mantenida anterior |
| journal | Registro estructurado de systemd |
| audit record | Registro parcial de evento del subsistema audit |
| boot ID | Identificador de un arranque |
| RPO | Objetivo de punto de recuperación |
| RTO | Objetivo de tiempo de recuperación |
| FIM | Monitoreo de integridad de archivos |
| Histeresis | Umbrales separados de disparo y recuperación |
| Canary | Validación acotada previa a cambio general |
| Rollback | Reversión planificada y comprobada |
| Deriva | Desviación entre estado observado y baseline |
| Gate | Decisión condicionada a evidencias y riesgos |
