# Anexo A — Comandos reproducidos en el aula

Desde el directorio del módulo, usuario sin privilegios. Todos los comandos de este catálogo se ejecutaron correctamente el 21-12-2026. No instalar paquetes ni ejecutar en producción; no se inicia ningún servicio. Para cada ejecución de modelo el resultado es un resultado de fixture.

## 01. baseline — [laboratorio](../laboratorios/01-baseline.md)

```bash
python3 -B codigo/baseline.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Baseline -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'ssh_root': 'COINCIDE', 'ssh_password': 'REVISAR', 'app_usuario': 'COINCIDE', 'backup_restore': 'COINCIDE', 'audit': 'NO_OBSERVADO'}
```

## 02. proc_propio — [laboratorio](../laboratorios/02-proc_propio.md)

```bash
python3 -B codigo/proc_propio.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Proc -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'uid_campos': 4, 'gid_campos': 4, 'cap_eff_hex': True, 'nnp_valido': True, 'seccomp_valido': True}
```

## 03. cuentas — [laboratorio](../laboratorios/03-cuentas.md)

```bash
python3 -B codigo/cuentas.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Cuentas -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'servicio': [], 'cuenta': ['SIN_DUENO', 'LOGIN_INTERACTIVO', 'BAJA_INCOMPLETA']}
```

## 04. modos — [laboratorio](../laboratorios/04-modos.md)

```bash
python3 -B codigo/modos.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Modos -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'antes': '0640', 'despues': '0600', 'propio': True, 'bytes': 5}
```

## 05. dac — [laboratorio](../laboratorios/05-dac.md)

```bash
python3 -B codigo/dac.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k DAC -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'dueno_w': True, 'grupo_r': True, 'grupo_w': False, 'otro_r': False}
```

## 06. acl — [laboratorio](../laboratorios/06-acl.md)

```bash
python3 -B codigo/acl.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k ACL -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'dueno_w': True, 'nombrado_r': True, 'nombrado_w': False, 'grupo_w': False, 'ajeno_r': False}
```

## 07. umask_aula — [laboratorio](../laboratorios/07-umask_aula.md)

```bash
python3 -B codigo/umask_aula.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Umask -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'archivo': '0600', 'directorio': '0700'}
```

## 08. rutas_seguras — [laboratorio](../laboratorios/08-rutas_seguras.md)

```bash
python3 -B codigo/rutas_seguras.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Rutas -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'regular': 'fixture', 'symlink': None, 'directorio': None, 'fuera': None}
```

## 09. reemplazo — [laboratorio](../laboratorios/09-reemplazo.md)

```bash
python3 -B codigo/reemplazo.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Reemplazo -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'aborto': False, 'intacto': True, 'publicado': True, 'contenido': 'nuevo', 'sha256_ok': True, 'temporales': 0}
```

## 10. bash_aula — [laboratorio](../laboratorios/10-bash_aula.md)

```bash
bash codigo/bash_aula.sh
python3 -B -m unittest discover -s tests -p test_linux21.py -k Bash -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
modo=600
copia_igual=si
```

## 11. capacidades — [laboratorio](../laboratorios/11-capacidades.md)

```bash
python3 -B codigo/capacidades.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Capacidades -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'nombres': ['NET_BIND_SERVICE'], 'perfil_minimo': True, 'excesivo': False}
```

## 12. no_new_privs — [laboratorio](../laboratorios/12-no_new_privs.md)

```bash
python3 -B codigo/no_new_privs.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k NNP -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'pr_get': 1, 'proc': True}
```

## 13. cgroups_modelo — [laboratorio](../laboratorios/13-cgroups_modelo.md)

```bash
python3 -B codigo/cgroups_modelo.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Cgroups -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'ok': True, 'exceso': False, 'negativo': False, 'saldo': [156, 6, 70]}
```

## 14. limites — [laboratorio](../laboratorios/14-limites.md)

```bash
python3 -B codigo/limites.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Limites -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'limite_acotado': True, 'hard_igual': True, 'aplicado': True}
```

## 15. montajes — [laboratorio](../laboratorios/15-montajes.md)

```bash
python3 -B codigo/montajes.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Montajes -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'tmp': True, 'falta': False, 'datos': True, 'desconocido': False}
```

## 16. sysctl_modelo — [laboratorio](../laboratorios/16-sysctl_modelo.md)

```bash
python3 -B codigo/sysctl_modelo.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Sysctl -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'fs.protected_symlinks': 'COINCIDE', 'fs.protected_hardlinks': 'COINCIDE', 'kernel.yama.ptrace_scope': 'PENDIENTE', 'net.ipv4.ip_forward': 'REVISAR'}
```

## 17. pam_modelo — [laboratorio](../laboratorios/17-pam_modelo.md)

```bash
python3 -B codigo/pam_modelo.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k PAM -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'valido': True, 'fallo_prev': False, 'requisite': False, 'desconocido': False}
```

## 18. ssh_claves — [laboratorio](../laboratorios/18-ssh_claves.md)

```bash
python3 -B codigo/ssh_claves.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k SSHClaves -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'tipo': 'ED25519', 'bits': 256, 'fingerprint_sha256': True, 'privada_restringida': True, 'publica': True}
```

## 19. ssh_cliente — [laboratorio](../laboratorios/19-ssh_cliente.md)

```bash
python3 -B codigo/ssh_cliente.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k SSHCliente -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'hostname': 'host-aula.invalid', 'user': 'fixture', 'port': '22', 'batchmode': 'yes', 'identitiesonly': 'yes', 'stricthostkeychecking': 'true', 'forwardagent': 'no'}
```

## 20. ssh_politica — [laboratorio](../laboratorios/20-ssh_politica.md)

```bash
python3 -B codigo/ssh_politica.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k SSHPolitica -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'permitrootlogin': 'COINCIDE', 'passwordauthentication': 'REVISAR', 'pubkeyauthentication': 'COINCIDE', 'permitemptypasswords': 'COINCIDE', 'allowagentforwarding': 'PENDIENTE'}
```

## 21. despliegue — [laboratorio](../laboratorios/21-despliegue.md)

```bash
python3 -B codigo/despliegue.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Despliegue -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'sin_consola': 'BLOQUEADO', 'sin_retest': 'REVERTIR_SEGUN_PLAN', 'completo': 'ACEPTACION_PENDIENTE_REVISION'}
```

## 22. sudo_politica — [laboratorio](../laboratorios/22-sudo_politica.md)

```bash
python3 -B codigo/sudo_politica.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Sudo -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'estado': True, 'lector_reinicio': False, 'sin_aprobacion': False, 'aprobado': True, 'otro': False}
```

## 23. unidad — [laboratorio](../laboratorios/23-unidad.md)

```bash
python3 -B codigo/unidad.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Unidad.test_sintaxis -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'sintaxis_aceptada': True, 'diagnostico': False, 'iniciado': False}
```

## 24. unidad_politica — [laboratorio](../laboratorios/24-unidad_politica.md)

```bash
python3 -B codigo/unidad_politica.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k UnidadPolitica -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'User': 'COINCIDE', 'NoNewPrivileges': 'COINCIDE', 'ProtectSystem': 'COINCIDE', 'ProtectHome': 'COINCIDE', 'PrivateTmp': 'COINCIDE', 'CapabilityBoundingSet': 'COINCIDE', 'UMask': 'REVISAR'}
```

## 25. reinicios — [laboratorio](../laboratorios/25-reinicios.md)

```bash
python3 -B codigo/reinicios.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Reinicios -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'decisiones': [True, True, True, False, True], 'modelo': True}
```

## 26. temporizador — [laboratorio](../laboratorios/26-temporizador.md)

```bash
python3 -B codigo/temporizador.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Temporizador -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'primera': True, 'solapada': False, 'fin': True, 'duplicada': False, 'siguiente': True}
```

## 27. red_modelo — [laboratorio](../laboratorios/27-red_modelo.md)

```bash
python3 -B codigo/red_modelo.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Red -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'admin': True, 'publico_ssh': False, 'https': True, 'db_publica': False, 'api_db': True}
```

## 28. apparmor_modelo — [laboratorio](../laboratorios/28-apparmor_modelo.md)

```bash
python3 -B codigo/apparmor_modelo.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k AppArmor -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'leer': True, 'escribir_entrada': False, 'secretos': False, 'resultado': True}
```

## 29. versiones — [laboratorio](../laboratorios/29-versiones.md)

```bash
python3 -B codigo/versiones.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Versiones -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'epoch': True, 'rc': False, 'revision': True, 'igual': True}
```

## 30. parches — [laboratorio](../laboratorios/30-parches.md)

```bash
python3 -B codigo/parches.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Parches -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'sin_aviso': 'PENDIENTE', 'faltante': 'APLICAR_EN_VENTANA', 'reinicio': 'REINICIO_PENDIENTE', 'retest': 'RETEST_PENDIENTE', 'cerrado': 'VERIFICADO_LOCAL'}
```

## 31. journal — [laboratorio](../laboratorios/31-journal.md)

```bash
python3 -B codigo/journal.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Journal -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'eventos': [{'unidad': 'api-aula.service', 'prioridad': 6, 'epoch_us': 1000000}, {'unidad': 'api-aula.service', 'prioridad': 3, 'epoch_us': 1500000}], 'errores': 1, 'mensaje_incluido': False}
```

## 32. audit_modelo — [laboratorio](../laboratorios/32-audit_modelo.md)

```bash
python3 -B codigo/audit_modelo.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Audit -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'a1': ['PATH', 'SYSCALL'], 'a2': ['SYSCALL']}
```

## 33. timeline — [laboratorio](../laboratorios/33-timeline.md)

```bash
python3 -B codigo/timeline.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Timeline -q
```

`Modelo de política sobre fixtures`. Resultado del programa:

```text
{'misma_arranque': 60, 'otro_arranque': None, 'utc_retrocede': True}
```

## 34. integridad — [laboratorio](../laboratorios/34-integridad.md)

```bash
python3 -B codigo/integridad.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Integridad -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'digests_64': True, 'cambio_detectado': True, 'reproducible': True}
```

## 35. respaldo — [laboratorio](../laboratorios/35-respaldo.md)

```bash
python3 -B codigo/respaldo.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Respaldo -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'restore': True, 'archivos': 2, 'sha256': True, 'tar_bytes': 10240}
```

## 36. bloqueo — [laboratorio](../laboratorios/36-bloqueo.md)

```bash
python3 -B codigo/bloqueo.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Bloqueo -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'conflicto': True, 'despues': True}
```

## 37. verificar_unidad — [laboratorio](../laboratorios/37-verificar_unidad.md)

```bash
python3 -B codigo/verificar_unidad.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Unidad.test_incompleta -q
```

`Mecanismo local nativo con alcance restringido`. Resultado del programa:

```text
{'valida': True, 'sin_exec': False, 'iniciado': False}
```

## 38. integrador — [laboratorio](../laboratorios/38-integrador.md)

```bash
python3 -B codigo/integrador.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Integrador -q
```

`Integración de resultados locales y pendientes`. Resultado del programa:

```text
{'controles': {'modo': 'PASA_LOCAL', 'dac_modelo': 'PASA_LOCAL', 'acl_modelo': 'PASA_LOCAL', 'umask': 'PASA_LOCAL', 'openat': 'PASA_LOCAL', 'rename': 'PASA_LOCAL', 'flock': 'PASA_LOCAL', 'proc_propio': 'PASA_LOCAL', 'cap_modelo': 'PASA_LOCAL', 'nnp_hijo': 'PASA_LOCAL', 'rlimit_hijo': 'PASA_LOCAL', 'ssh_keygen': 'PASA_LOCAL', 'ssh_cliente': 'PASA_LOCAL', 'sudo_modelo': 'PASA_LOCAL', 'systemd_sintaxis': 'PASA_LOCAL', 'red_modelo': 'PASA_LOCAL', 'mac_modelo': 'PASA_LOCAL', 'dpkg': 'PASA_LOCAL', 'journal_modelo': 'PASA_LOCAL', 'audit_modelo': 'PASA_LOCAL', 'integridad': 'PASA_LOCAL', 'restore': 'PASA_LOCAL', 'cambio_modelo': 'PASA_LOCAL', 'sshd_efectivo': 'NO_EJECUTADO', 'sesion_ssh_real': 'NO_EJECUTADO', 'sudo_visudo': 'NO_EJECUTADO', 'pam_real': 'NO_EJECUTADO', 'acl_kernel': 'NO_EJECUTADO', 'systemd_runtime': 'NO_EJECUTADO', 'cgroups_runtime': 'NO_EJECUTADO', 'sysctl_real': 'NO_EJECUTADO', 'firewall_real': 'NO_EJECUTADO', 'apparmor_real': 'NO_EJECUTADO', 'auditd_real': 'NO_EJECUTADO', 'journal_real': 'NO_EJECUTADO', 'parches_reboot': 'NO_EJECUTADO', 'restore_vps': 'NO_EJECUTADO', 'consola_rollback': 'NO_EJECUTADO'}, 'locales': 23, 'total': 38, 'gate': 'PENDIENTE'}
```

## Sintaxis y regresión completa

```bash
bash -n codigo/bash_aula.sh
python3 -B -m unittest discover -s tests -v
```

170 métodos de prueba; sin saltos.
