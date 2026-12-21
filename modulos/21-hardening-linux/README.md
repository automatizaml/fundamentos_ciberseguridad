# Módulo 21 — Hardening Linux, SSH, sudo, systemd y auditoría

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Anterior: APIs, identidad e IA](../20-apis-identidad-ia/README.md)

**Versión 0.21 · 21 de diciembre de 2026 · disponible para revisión.** Primera unidad de infraestructura. 51 lecciones, 38 laboratorios (37 programas Python originales y un Bash), 170 pruebas y anexos de operación.

El objetivo no es memorizar una configuración supuestamente universal: comprender exactamente qué mecanismo Linux aplica una restricción, cuándo no alcanza, qué dependencia puede romperse y cómo demostrar el resultado manteniendo recuperación. Orientado a Ubuntu Server y VPS, con comprobaciones locales Debian y escenarios sintéticos inspirados en servicios documentales, RAG y ERP.

## Objetivos

- Razonar credenciales, DAC, ACL, umask, rutas, capacidades, namespaces, NNP, seccomp y controles de kernel con evidencia.
- Diseñar acceso remoto SSH (cliente/servidor), PAM, delegación sudo, prevenir lockout y separar planos de administración.
- Razonar units systemd, dependencias, sandbox, identidades, recursos, timers y reinicios; distinguir sintaxis de ejecución.
- Delimitar exposición IPv4/IPv6, firewall, AppArmor, seguridad de paquetes, backports y retest de reboot.
- Diseñar trazabilidad journal/audit, tiempo, integridad, continuidad y recuperación.
- Aplicar conceptos a Firmatraza, Deepquery y Odoo y crear expediente de evaluación verificable.

## Ruta propuesta

| Bloque | Lecciones | Resultado |
|---|---|---|
| I. Método y mecanismos Linux | 01–16 | Matriz de credenciales, archivos y ejecución |
| II. Kernel e identidad remota | 17–24 | Plan SSH/sudo sin pérdida de acceso |
| III. Servicios y aislamiento | 25–32 | Diseño systemd y segmentación |
| IV. Mantenimiento y evidencia | 33–44 | Parches, logs, backups y diagnóstico |
| V. Proyectos y aceptación | 45–51 | Arquitectura SaaS y gate |

Requisitos: módulos 03, 04, 08, 11, 14–20. Linux de laboratorio propio, Python 3.12, Bash, OpenSSH cliente, systemd-analyze, dpkg; no privilegios. No instalar paquetes automáticamente. Mac/Windows pueden estudiar teoría y modelos portables, pero los laboratorios Linux reales requieren entorno Linux compatible. En Ubuntu comprueba edición local; systemd y OpenSSH pueden diferir de los del aula. No aplicar cambios de sudo/PAM/sshd, firewall, sysctl, AppArmor o systemd, ni reiniciar, instalar, iniciar servicios o conectar a red. Todos los datos de código son sintéticos; archivos propios y temporales.

## Lecciones (51)

1. [Hardening como ingeniería de reducción de riesgo](01-metodo.md)
2. [Kernel, espacio de usuario, syscalls y referencia de seguridad](02-modelo-linux.md)
3. [Inventario de servicios, versiones y superficies de exposición](03-inventario.md)
4. [UID, GID, cuentas de servicio y ciclo de vida](04-usuarios.md)
5. [Permisos POSIX octales, tipo, propietario y grupo](05-modos.md)
6. [Decisión DAC, permisos de directorio y casos negativos](06-dac.md)
7. [ACL POSIX, máscara efectiva, herencia y grupos](07-acl.md)
8. [Umask, creación de archivos y directorios privados](08-umask.md)
9. [Resolución de rutas, symlinks, fd y TOCTOU](09-rutas.md)
10. [Escritura segura, rename, fsync y bloqueo](10-atomicidad.md)
11. [Bash para automatización defensiva: quoting, errores y temporales](11-bash-seguro.md)
12. [Capabilities, mínimo privilegio y conjuntos de proceso](12-capabilities.md)
13. [NoNewPrivileges, seccomp y aislamiento de syscalls](13-nnp-seccomp.md)
14. [Namespaces, cgroups y límites de frontera de aislamiento](14-namespaces.md)
15. [RLIMIT, descriptores, recursos por proceso y disponibilidad](15-rlimits.md)
16. [Montajes, fstab, nodev, nosuid, noexec y almacenamiento](16-mounts.md)
17. [Sysctl: políticas de kernel, persistencia y rollback](17-sysctl.md)
18. [PAM, NSS, política de autenticación y bloqueo de acceso](18-pam.md)
19. [SSH protocolo, host key, autenticación y canales](19-ssh-arquitectura.md)
20. [Ciclo de llaves SSH, authorized_keys, CA y sesiones](20-ssh-llaves.md)
21. [Configuración SSH cliente, precedencia y verificación nativa](21-ssh-config.md)
22. [sshd_config efectivo, Include, Match y autenticación](22-sshd-politica.md)
23. [Prevenir el bloqueo remoto: consola, canary y rollback](23-ssh-lockout.md)
24. [sudo, sudoers, visudo y delegación mínima](24-sudo.md)
25. [systemd: manager, unit, estados, dependencias y drop-ins](25-systemd-modelo.md)
26. [Sandbox de systemd: filesystem, privilegios y secretos](26-systemd-sandbox.md)
27. [Reinicio, watchdog, salud y bucles de fallo](27-systemd-restart.md)
28. [Cgroups v2 y resource control mediante systemd](28-cgroups-systemd.md)
29. [systemd timers, cron, jobs de mantenimiento e idempotencia](29-timers.md)
30. [Segmentación, socket binding, redes administrativas y firewall](30-red.md)
31. [UFW, nftables, conntrack y políticas IPv4/IPv6](31-firewall.md)
32. [AppArmor, LSM, DAC y perfiles de confinamiento](32-apparmor.md)
33. [APT/dpkg, cadenas de confianza, versiones y backports](33-paquetes.md)
34. [Actualizaciones de seguridad, unattended-upgrades, reboot y retest](34-parches.md)
35. [Journal de systemd: eventos estructurados, consultas y privacidad](35-journal.md)
36. [Audit subsystem, auditd y trazabilidad de acciones](36-audit.md)
37. [Tiempo UTC, monotónico, sincronización y correlación](37-relojes.md)
38. [Integridad de archivos, baseline, procedencia y deriva](38-integridad.md)
39. [Backups verificables: consistencia, restauración y RPO/RTO](39-restore.md)
40. [Bloqueos, concurrencia de tareas y jobs de mantenimiento](40-bloqueos.md)
41. [Validación nativa de unidades, configuración estática y canarios](41-verify-unit.md)
42. [Disponibilidad bajo hardening: diagnóstico por capas y métricas](42-observabilidad.md)
43. [Persistencia, rotación, capacidad de disco y telemetría remota](43-retencion.md)
44. [Gestión de VPS, red de administración y acceso de emergencia](44-administracion-vps.md)
45. [Caso longitudinal Firmatraza: configuración segura y evidencia de firma](45-firmatraza.md)
46. [Caso Deepquery: RAG, procesos, secretos y aislamiento](46-deepquery.md)
47. [Caso Odoo multicompañía: servicios Linux, datos, proxy y backup](47-odoo.md)
48. [Incidente de seguridad en un servidor: contención y evidencia](48-incident.md)
49. [Cambios en producción: secuencia autorizada, canario y rollback](49-metodo-cambio.md)
50. [Baseline operativo, excepciones y evaluación de madurez](50-baseline-final.md)
51. [Proyecto integrador: expediente de hardening reproducible](51-integrador.md)

## Laboratorios (38)

1. [Baseline](laboratorios/01-baseline.md) · [código](codigo/baseline.py)
2. [Proc propio](laboratorios/02-proc_propio.md) · [código](codigo/proc_propio.py)
3. [Cuentas](laboratorios/03-cuentas.md) · [código](codigo/cuentas.py)
4. [Modos](laboratorios/04-modos.md) · [código](codigo/modos.py)
5. [Dac](laboratorios/05-dac.md) · [código](codigo/dac.py)
6. [Acl](laboratorios/06-acl.md) · [código](codigo/acl.py)
7. [Umask aula](laboratorios/07-umask_aula.md) · [código](codigo/umask_aula.py)
8. [Rutas seguras](laboratorios/08-rutas_seguras.md) · [código](codigo/rutas_seguras.py)
9. [Reemplazo](laboratorios/09-reemplazo.md) · [código](codigo/reemplazo.py)
10. [Bash aula](laboratorios/10-bash_aula.md) · [código](codigo/bash_aula.sh)
11. [Capacidades](laboratorios/11-capacidades.md) · [código](codigo/capacidades.py)
12. [No new privs](laboratorios/12-no_new_privs.md) · [código](codigo/no_new_privs.py)
13. [Cgroups modelo](laboratorios/13-cgroups_modelo.md) · [código](codigo/cgroups_modelo.py)
14. [Limites](laboratorios/14-limites.md) · [código](codigo/limites.py)
15. [Montajes](laboratorios/15-montajes.md) · [código](codigo/montajes.py)
16. [Sysctl modelo](laboratorios/16-sysctl_modelo.md) · [código](codigo/sysctl_modelo.py)
17. [Pam modelo](laboratorios/17-pam_modelo.md) · [código](codigo/pam_modelo.py)
18. [Ssh claves](laboratorios/18-ssh_claves.md) · [código](codigo/ssh_claves.py)
19. [Ssh cliente](laboratorios/19-ssh_cliente.md) · [código](codigo/ssh_cliente.py)
20. [Ssh politica](laboratorios/20-ssh_politica.md) · [código](codigo/ssh_politica.py)
21. [Despliegue](laboratorios/21-despliegue.md) · [código](codigo/despliegue.py)
22. [Sudo politica](laboratorios/22-sudo_politica.md) · [código](codigo/sudo_politica.py)
23. [Unidad](laboratorios/23-unidad.md) · [código](codigo/unidad.py)
24. [Unidad politica](laboratorios/24-unidad_politica.md) · [código](codigo/unidad_politica.py)
25. [Reinicios](laboratorios/25-reinicios.md) · [código](codigo/reinicios.py)
26. [Temporizador](laboratorios/26-temporizador.md) · [código](codigo/temporizador.py)
27. [Red modelo](laboratorios/27-red_modelo.md) · [código](codigo/red_modelo.py)
28. [Apparmor modelo](laboratorios/28-apparmor_modelo.md) · [código](codigo/apparmor_modelo.py)
29. [Versiones](laboratorios/29-versiones.md) · [código](codigo/versiones.py)
30. [Parches](laboratorios/30-parches.md) · [código](codigo/parches.py)
31. [Journal](laboratorios/31-journal.md) · [código](codigo/journal.py)
32. [Audit modelo](laboratorios/32-audit_modelo.md) · [código](codigo/audit_modelo.py)
33. [Timeline](laboratorios/33-timeline.md) · [código](codigo/timeline.py)
34. [Integridad](laboratorios/34-integridad.md) · [código](codigo/integridad.py)
35. [Respaldo](laboratorios/35-respaldo.md) · [código](codigo/respaldo.py)
36. [Bloqueo](laboratorios/36-bloqueo.md) · [código](codigo/bloqueo.py)
37. [Verificar unidad](laboratorios/37-verificar_unidad.md) · [código](codigo/verificar_unidad.py)
38. [Integrador](laboratorios/38-integrador.md) · [código](codigo/integrador.py)

## Anexos, evaluación y plantillas

- [A. 78 ejecuciones de programas, filtros y regresión](anexos/A-comandos-ejecutados.md)
- [B. 170 comandos individuales de regresión](anexos/B-regresion.md)
- [C. 149 consultas Linux y preflight de referencia no ejecutadas](anexos/C-consultas-linux.md)
- [D. 78 recetas de diagnóstico](anexos/D-recetas.md)
- [E. 42 comprobaciones propuestas para staging (pendientes)](anexos/E-staging.md)
- [F. Ocho talleres transversales](anexos/F-talleres.md)
- [18 plantillas CSV](plantillas/README.md), [glosario](glosario.md), [evaluación](evaluacion.md), [soluciones](soluciones.md).
- [Registro de pruebas](registro-pruebas.md), [resultados](fixtures/resultados-locales.json), [catálogo técnico de fuentes](../../docs/referencias.md).

## Ejecutar regresión y proyecto

Desde el directorio del módulo, entorno Linux de aula compatible:

```bash
python3 -B -m unittest discover -s tests -v
python3 -B codigo/integrador.py
```

**170 métodos aprobados, 248 ejecuciones registradas** (incluye comandos individuales de los mismos métodos, no pruebas adicionales). Los modelos tienen casos positivos/negativos, y existen operaciones reales Linux restringidas a procesos hijos, ficheros de fixture, claves SSH efímeras, evaluación estática de cliente y units, dpkg y restore. No hay despliegue real, tráfico SSH, daemon ni sandbox activo. 23/38 condiciones pasan localmente; 15 pendientes de pruebas reales, por lo que el gate es PENDIENTE. No se certifican sistemas productivos ni conformidad CIS.

**Siguiente unidad:** [módulo 22 — Docker, cgroups, namespaces, virtualización, SBOM y CI/CD](../22-seguridad-contenedores/README.md).
