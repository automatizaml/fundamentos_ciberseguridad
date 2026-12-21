# Registro técnico — 21-12-2026

## Entorno de comprobación
Linux Debian 13.7, kernel 6.18.64 x86_64, CPython 3.12.16, usuario sin root, Bash 5.2.37, GNU coreutils 9.7, dpkg 1.22.22, OpenSSH cliente 10.0p2 Debian-7+deb13u4 (OpenSSL 3.5.10), systemd 257.13-1~deb13u1. No se instala software, se conectan sockets de red ni se elevan privilegios. Las referencias para Ubuntu no fueron ejecutadas en Ubuntu, macOS ni Windows.

## Resultados observados

- [Regresión completa](fixtures/resultados-regresion.txt): **170 tests, OK**; tres métodos matriciales, 136 subcasos (36 DAC, 36 sudo y 64 red; no sumar a los métodos). Cero saltos.
- [Manifesto de ejecución](fixtures/comandos-verificados.json): 248 entradas exitosas (38 demos + 38 filtros de suite + Bash -n + regresión completa + 170 comandos individuales de los mismos tests).
- [Salidas de demos](fixtures/resultados-locales.json): texto de resultados, no configuración real. Las llaves, huellas completas y contenidos privados no se imprimen.
- Stat/chmod 0640→0600, umask de hijo 0600/0700, openat relativo de fixture con rechazo de symlink/objeto fuera del contrato, reemplazo local con aborto y fsync, flock exclusivo y conflicto. NNP aplicado exclusivamente al hijo propio, RLIMIT_NOFILE reducido solo en hijo, lectura mínima de proc propio.
- ssh-keygen Ed25519 (256 bits) clave efímera sin passphrase exclusivamente para demo, modo 0600, destruida con temporales; ssh -G sobre config aislada y alias .invalid sin conexión, forwardagent=no y stricthostkeychecking=true en esta versión.
- systemd-analyze verify real acepta unit completo, rechaza unit de fixture sin ExecStart; no daemon-reload, no inicio de servicio. dpkg --compare-versions: pares de aula; sin inspección/instalación de paquetes; Bash -n y ejecución de script propio restringido.
- SHA-256 local, restore de dos miembros tar cerrados (10.240 bytes, hashes concordantes); no extractor genérico ni recuperación de base de datos.
- Gate: 23 PASA_LOCAL (mezcla de nativo y declarativo), 15 NO_EJECUTADO, 38 condiciones; estado PENDIENTE.

## Límites y pendientes

No se ha validado configuración de servidor sshd en ejecución (entorno no dispone del runtime dir necesario), autenticación real, sudo/visudo, PAM, ACL kernel, sandbox systemd activo, cgroups efectivos, sysctl, firewall, AppArmor, auditd, journal real ni reboot/parches, restore de VPS o consola de recuperación. Herramientas sudo/visudo/getfacl/nft/ufw/auditctl/AppArmor no disponibles en este entorno. No se simula que se comprobó un host. Los anexos C/E son referencias y criterios de validación no ejecutados; D/F guías y talleres. Los tres casos de proyectos no corresponden a análisis de infraestructuras reales. No se certifica conformidad legal, CIS ni seguridad operativa.

Los resultados dependen de edición y mecanismos del entorno; ausencia de dependencia significa NO_EJECUTADO, no PASS. Repetir en VM propia con autorización y revisar [protocolo staging](anexos/E-staging.md). No ejecutar como root ni en producción.
