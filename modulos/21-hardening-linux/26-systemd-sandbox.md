# 26. Sandbox de systemd: filesystem, privilegios y secretos

[Índice](README.md) · [Anterior](25-systemd-modelo.md) · [Siguiente](27-systemd-restart.md)

### Aplicar mínimo privilegio a servicio

systemd.exec describe directivas de credenciales, entorno, namespace, límites, filesystem y syscall. Para API backend típica, User/Group dedicados (no root), NoNewPrivileges, UMask, PrivateTmp, ProtectSystem, ProtectHome y CapabilityBoundingSet pueden reducir autoridad. ProtectSystem=strict restringe escritura a sistema según mount namespace; ReadWritePaths/StateDirectory/RuntimeDirectory permiten excepciones controladas, pero no conceden permisos DAC por sí; si mount real ro o ruta no disponible, no resuelve. ProtectHome limita vistas /home, /root y /run/user según valor; PrivateTmp proporciona vista temporal propia; no esconder datos de aplicación necesarios sin staging. PrivateDevices restringe dispositivos; RestrictAddressFamilies limita familias de socket, no destino por IP ni egreso completo. DynamicUser cambia esquema de identidad y directorios; evaluar persistencia/ownership antes de usar. SystemCallFilter protege syscall surface, necesita perfil y tests. NoNewPrivileges no elimina capacidades existentes.

| Control | Reduce | No garantiza |
|---|---|---|
| User=servicio | Privilegios por identidad | ACL de negocio |
| ProtectSystem | Escritura de paths | Lectura de secretos o red |
| ReadWritePaths | Excepción acotada | Autoridad DAC automática |
| PrivateTmp | Intercambio por temp global | Inocuidad de archivos |
| CapabilityBoundingSet= | Poderes de exec según regla | Ausencia de todos fds/mounts |
| UMask=0077 | Modo de objetos nuevos | Archivos existentes/ACL |
| NoNewPrivileges | Ganar privilege via exec | Remover poderes actuales |

Secrets: evitar Environment con raw público visible en propiedades o logs; preferir mecanismo de credenciales/gestor soportado (LoadCredential y alternativas según versión y política), archivos privados, identidad de servicio acotada, evitar volcar env. No incluir secreto en unit, repo, argumento de comando o salida; no asumir que root host no puede leerlo. Separar worker de API/DB/correo.

Unidad_politica.py compara siete directivas declarativas: UMask 0022 REVISAR, otras coinciden. No aplica sandbox ni score systemd. La unidad nativa es ilustrativa oneshot nunca iniciada. En staging: añadir hardening por grupos, probar endpoints, escritura exactamente en state dir, lectura legítima, negativas sobre rutas de fixture, sockets/familias esperadas, logs y restart. systemd-analyze security da evaluación heurística, no demuestra control real ni riesgo de aplicación; el perfil debe adaptarse. No desactivar controles globalmente por error; localizar qué requisito necesita excepción mínima.

**Pregunta:** ReadWritePaths permite escritura si usuario carece de w en directorio? No. Es excepción de namespace, DAC/ACL y FS siguen aplicando.

## Práctica y comprobación

Realiza el [laboratorio 24](laboratorios/24-unidad_politica.md) con [código original](codigo/unidad_politica.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R459, R484, R481 en [referencias](../../docs/referencias.md).
