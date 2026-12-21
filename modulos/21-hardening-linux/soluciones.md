# Soluciones razonadas — evaluación

1. Kernel media recursos y derechos; UID/GID identifican sujeto, effective UID influye en permisos, grupos suplementarios amplían clase autorizada. Capabilities fragmentan parte del poder de root, NNP evita ganar privilegios via exec según semántica Linux, seccomp limita syscalls; ninguno sustituye autorización de aplicación ni elimina privilegios previos. 10 pts si distingue mecanismos y límites.
2. 0666 & ~0027 = 0640; ACL efectiva r por mask, sin x en padre no se resuelve el nombre aunque archivo r. TOCTOU: nombre entre comprobación y uso puede cambiar. Usar descriptor y restricciones de apertura para conjunto controlado, comprobar tipo; publicación por rename local y fsync según contrato. 12 pts: 3+3+3+3.
3. Revisión de versión/preflight efectivo, fingerprint por canal fiable, clave personal, procesos de revocación, restricciones de métodos/canales y Match; mantener acceso previo y consola autorizada; sesión nueva positiva y negativa en VM; rollback por plan si falla. 12 pts: identidad 3, política 3, retest 3, continuidad 3.
4. Rol y comando estrecho con argumentos revisados, ruta controlada, separación de deploy/runtime, visudo verifica sintaxis, sudo decide política y PAM contribuye autenticación y controles de cuenta. Cuenta emergencia con custodia y auditoría. 8 pts: 2+2+2+2.
5. Unit y contexto: User, Group, NNP, ProtectSystem, ProtectHome, PrivateTmp, CapabilityBoundingSet, UMask (seis o más, explicar necesidad/compatibilidad); estado acotado y credencial controlada; cuotas memoria/CPU/tareas; verificar sintaxis, después runtime y salud. 12 pts.
6. Proxy HTTPS público, SSH solo red autorizada, DB/índice internos, firewall proveedor/host con IPv4/v6, reglas explícitas, AppArmor complementa DAC; no aceptar solo listener. 10 pts.
7. Epoch 1 vence sin mirar upstream 2.0-3; tilde ordena rc antes de final. Aviso oficial distro y versión de paquete instalada/ejecutada, backup/consola, canario, reboot autorizado, retest y aborto. 8 pts.
8. Journal de servicio vs audit kernel; agrupar records por ID, PRIORITY menor más grave, no exportar MESSAGE crudo; reloj monotónico inviable entre boots, UTC con incertidumbre; límites de cobertura y pérdidas. 8 pts.
9. RPO: pérdida potencial 5h20; diario no cumple 15min. RTO: 120000 MB / 80 MB/s = 1500 s = 25 min antes de etapas restantes; 65 min restantes. DB/filestore y evidencia/ACL según producto; SHA de fixture verifica igualdad no autenticidad independiente. 10 pts.
10. 23 condiciones locales, 15 no ejecutadas, pendiente. Separar nativo/modelo, 42 criterios de staging, owner/retención/cambio/riesgos y no tocar host. 10 pts.

Se admiten alternativas técnicamente justificadas, evaluando su compatibilidad con roles, versión y riesgo. No se certifica seguridad de producción.
