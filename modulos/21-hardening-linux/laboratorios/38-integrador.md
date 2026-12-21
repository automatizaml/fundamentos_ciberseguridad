# Laboratorio 38 — Integrador

[Índice](../README.md) · Lecciones relacionadas: [51](../51-integrador.md) · [Código](../codigo/integrador.py)

**Modalidad:** Integración de resultados locales y pendientes. Usuario sin privilegios, Linux de aula; nunca usar configuraciones, servicios, datos ni credenciales reales.

## 1. Leer el código y predecir

Lee el docstring, la función demo y las comprobaciones de la clase `Integrador` en [tests](../tests/test_linux21.py). Anota qué entrada se crea, qué operación o regla se ejecuta y qué campos serían un fallo. Diferencia observación local de estado esperado.

## 2. Ejecutar exactamente

Desde la raíz del módulo:

```bash
python3 -B codigo/integrador.py
python3 -B -m unittest discover -s tests -p test_linux21.py -k Integrador -q
```

Resultado de una ejecución verificada:

```text
{'controles': {'modo': 'PASA_LOCAL', 'dac_modelo': 'PASA_LOCAL', 'acl_modelo': 'PASA_LOCAL', 'umask': 'PASA_LOCAL', 'openat': 'PASA_LOCAL', 'rename': 'PASA_LOCAL', 'flock': 'PASA_LOCAL', 'proc_propio': 'PASA_LOCAL', 'cap_modelo': 'PASA_LOCAL', 'nnp_hijo': 'PASA_LOCAL', 'rlimit_hijo': 'PASA_LOCAL', 'ssh_keygen': 'PASA_LOCAL', 'ssh_cliente': 'PASA_LOCAL', 'sudo_modelo': 'PASA_LOCAL', 'systemd_sintaxis': 'PASA_LOCAL', 'red_modelo': 'PASA_LOCAL', 'mac_modelo': 'PASA_LOCAL', 'dpkg': 'PASA_LOCAL', 'journal_modelo': 'PASA_LOCAL', 'audit_modelo': 'PASA_LOCAL', 'integridad': 'PASA_LOCAL', 'restore': 'PASA_LOCAL', 'cambio_modelo': 'PASA_LOCAL', 'sshd_efectivo': 'NO_EJECUTADO', 'sesion_ssh_real': 'NO_EJECUTADO', 'sudo_visudo': 'NO_EJECUTADO', 'pam_real': 'NO_EJECUTADO', 'acl_kernel': 'NO_EJECUTADO', 'systemd_runtime': 'NO_EJECUTADO', 'cgroups_runtime': 'NO_EJECUTADO', 'sysctl_real': 'NO_EJECUTADO', 'firewall_real': 'NO_EJECUTADO', 'apparmor_real': 'NO_EJECUTADO', 'auditd_real': 'NO_EJECUTADO', 'journal_real': 'NO_EJECUTADO', 'parches_reboot': 'NO_EJECUTADO', 'restore_vps': 'NO_EJECUTADO', 'consola_rollback': 'NO_EJECUTADO'}, 'locales': 23, 'total': 38, 'gate': 'PENDIENTE'}
```

Resultado del conjunto de pruebas asociado:

```text
----------------------------------------------------------------------
Ran 4 tests in 0.164s

OK
```

## 3. Oráculo negativo y análisis

Revisa las aserciones de la clase indicada y localiza cómo se formula una condición de rechazo o una limitación; si solo observa una propiedad, formula el negativo de staging sin ejecutarlo. Reproduce las pruebas; registra la diferencia entre lo que devuelve el programa y el criterio que observa la prueba. Trabaja únicamente sobre una copia del fixture y evita cambios a funciones que reciben rutas o comandos. 

## 4. Evidencia

Completa fecha UTC, edición de herramienta, comando, resultado/retorno, alcance, control, limitación y siguiente paso. Un retorno 0 no prueba producción; un modelo no ejecuta la política Linux real. Ante dependencia ausente, marca NO_EJECUTADO, no PASS.
