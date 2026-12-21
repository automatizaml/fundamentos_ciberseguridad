# Anexo A — Comandos realmente ejecutados

Desde la raíz del módulo, Linux de aula sin privilegios. Cada demo y conjunto de pruebas se verificó; operaciones de mecanismos locales, modelos, compilación C propia y criptografía local. Ningún comando usa Docker, daemon, registry ni red.

## 01. [virtualizacion](../laboratorios/01-virtualizacion.md)

~~~bash
python3 -B codigo/virtualizacion.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Virtualizacion -q
~~~

Salida:

~~~text
{'parseador_no_confiable': 'VM', 'api': 'CONTENEDOR_EVALUAR', 'sin_capacidad': 'REVISAR_CAPACIDAD'}
~~~

## 02. [runtime](../laboratorios/02-runtime.md)

~~~bash
python3 -B codigo/runtime.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Runtime -q
~~~

Salida:

~~~text
{'base': [], 'rechazado': ['privileged', 'uid']}
~~~

## 03. [oci](../laboratorios/03-oci.md)

~~~bash
python3 -B codigo/oci.py
python3 -B -m unittest discover -s tests -p test_container22.py -k OCI -q
~~~

Salida:

~~~text
{'manifest': 'sha256:f855a99a999b1dcef392880b2ea3ac9368a2cd5af7faad8318a2964c1caea0d3', 'diff_id': 'sha256:25589ed4fa978cec25515069608138ec669964347a9b7c9e809f69bd9dfa0ed1', 'user': '10001:10001', 'blobs': 3, 'reproducible': True, 'layout': True}
~~~

## 04. [capas](../laboratorios/04-capas.md)

~~~bash
python3 -B codigo/capas.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Capas -q
~~~

Salida:

~~~text
{'estado': ['estado.txt'], 'valor': 'v2', 'bytes_en_capa_anterior': True}
~~~

## 05. [plataforma](../laboratorios/05-plataforma.md)

~~~bash
python3 -B codigo/plataforma.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Plataforma -q
~~~

Salida:

~~~text
{'amd': True, 'arm': True, 'distintos': True}
~~~

## 06. [namespaces](../laboratorios/06-namespaces.md)

~~~bash
python3 -B codigo/namespaces.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Namespaces -q
~~~

Salida:

~~~text
{'tipos': {'mnt': True, 'pid': True, 'net': True, 'user': True, 'ipc': True, 'uts': True, 'cgroup': True}, 'uid_propio_mapeado': True, 'lineas_mapa': 1}
~~~

## 07. [sonda](../laboratorios/07-sonda.md)

~~~bash
python3 -B codigo/sonda.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Sonda -q
~~~

Salida:

~~~text
{'sin_interp': True, 'no_root': True, 'gid_no_root': True, 'nnp_observado': True, 'root_ro_observado': True, 'docker': False}
~~~

## 08. [uidmap](../laboratorios/08-uidmap.md)

~~~bash
python3 -B codigo/uidmap.py
python3 -B -m unittest discover -s tests -p test_container22.py -k UIDMap -q
~~~

Salida:

~~~text
{'root': 100000, 'app': 110001, 'ultimo': 165535, 'sin_mapa': None}
~~~

## 09. [cgroup](../laboratorios/09-cgroup.md)

~~~bash
python3 -B codigo/cgroup.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Cgroup -q
~~~

Salida:

~~~text
{'cpu_equivalente': 1.5, 'memoria': 'PRESION', 'reserva_restante_mib': 512}
~~~

## 10. [workflow](../laboratorios/10-workflow.md)

~~~bash
python3 -B codigo/workflow.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Workflow -q
~~~

Salida:

~~~text
{'pr': [], 'mutado': ['permisos', 'pin']}
~~~

## 11. [red](../laboratorios/11-red.md)

~~~bash
python3 -B codigo/red.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Red -q
~~~

Salida:

~~~text
{'proxy_api': True, 'proxy_db': False, 'api_db': True, 'db_api_reachable': True, 'db_api_required': False}
~~~

## 12. [puertos](../laboratorios/12-puertos.md)

~~~bash
python3 -B codigo/puertos.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Puertos -q
~~~

Salida:

~~~text
{'local': 'LOOPBACK', 'v4': 'TODAS_INTERFACES', 'v6': 'TODAS_INTERFACES'}
~~~

## 13. [egreso](../laboratorios/13-egreso.md)

~~~bash
python3 -B codigo/egreso.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Egreso -q
~~~

Salida:

~~~text
{'api': True, 'db': False, 'otro': False}
~~~

## 14. [volumen](../laboratorios/14-volumen.md)

~~~bash
python3 -B codigo/volumen.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Volumen -q
~~~

Salida:

~~~text
{'lectura': True, 'escritura_api': False, 'bind_no_previsto': False}
~~~

## 15. [contexto](../laboratorios/15-contexto.md)

~~~bash
python3 -B codigo/contexto.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Contexto -q
~~~

Salida:

~~~text
{'nombres': ['app.py', 'requirements.lock'], 'determinista': True, 'excluido': True}
~~~

## 16. [dockerfile](../laboratorios/16-dockerfile.md)

~~~bash
python3 -B codigo/dockerfile.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Dockerfile -q
~~~

Salida:

~~~text
{'aceptado': [], 'rechazado': ['base', 'fuera_perfil', 'usuario']}
~~~

## 17. [cache](../laboratorios/17-cache.md)

~~~bash
python3 -B codigo/cache.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Cache -q
~~~

Salida:

~~~text
{'igual': True, 'cambio_codigo': True, 'otra_plataforma': True}
~~~

## 18. [secretos](../laboratorios/18-secretos.md)

~~~bash
python3 -B codigo/secretos.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Secretos -q
~~~

Salida:

~~~text
{'actual': True, 'antigua': False, 'cruzada': False}
~~~

## 19. [compose_modelo](../laboratorios/19-compose_modelo.md)

~~~bash
python3 -B codigo/compose_modelo.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Compose -q
~~~

Salida:

~~~text
{'perfil': [], 'privileged': ['privileged', 'read_only']}
~~~

## 20. [health](../laboratorios/20-health.md)

~~~bash
python3 -B codigo/health.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Health -q
~~~

Salida:

~~~text
{'estados': ['starting', 'healthy', 'healthy', 'healthy', 'unhealthy', 'healthy'], 'no_reinicia': True}
~~~

## 21. [telemetria](../laboratorios/21-telemetria.md)

~~~bash
python3 -B codigo/telemetria.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Telemetria -q
~~~

Salida:

~~~text
{'eventos': 2, 'errores': 1, 'contenido_omitido': True}
~~~

## 22. [backup](../laboratorios/22-backup.md)

~~~bash
python3 -B codigo/backup.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Backup -q
~~~

Salida:

~~~text
{'restore': True, 'hashes': True, 'miembros': 2, 'segunda_rechazada': True}
~~~

## 23. [procedencia](../laboratorios/23-procedencia.md)

~~~bash
python3 -B codigo/procedencia.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Procedencia -q
~~~

Salida:

~~~text
{'contrato': True, 'otro_builder': False, 'otro_commit': False}
~~~

## 24. [sbom](../laboratorios/24-sbom.md)

~~~bash
python3 -B codigo/sbom.py
python3 -B -m unittest discover -s tests -p test_container22.py -k SBOM -q
~~~

Salida:

~~~text
{'validos': 3, 'agregados': ['json'], 'quitados': [], 'cambiados': ['api']}
~~~

## 25. [vex](../laboratorios/25-vex.md)

~~~bash
python3 -B codigo/vex.py
python3 -B -m unittest discover -s tests -p test_container22.py -k VEX -q
~~~

Salida:

~~~text
{'sin': 'BLOQUEAR', 'vigente': 'EXCEPCION_REVISADA', 'vencida': 'BLOQUEAR'}
~~~

## 26. [firma](../laboratorios/26-firma.md)

~~~bash
python3 -B codigo/firma.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Firma -q
~~~

Salida:

~~~text
{'firma_valida': True, 'otro_subject': False, 'alterado': False, 'bytes': 64}
~~~

## 27. [git_aula](../laboratorios/27-git_aula.md)

~~~bash
python3 -B codigo/git_aula.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Git -q
~~~

Salida:

~~~text
{'sha_40': True, 'cambio': True, 'padre': True, 'limpio': True}
~~~

## 28. [rollout](../laboratorios/28-rollout.md)

~~~bash
python3 -B codigo/rollout.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Rollout -q
~~~

Salida:

~~~text
{'rollback': True, 'promovido': True, 'stale_rechazado': True, 'revision': 1}
~~~

## 29. [gate](../laboratorios/29-gate.md)

~~~bash
python3 -B codigo/gate.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Gate -q
~~~

Salida:

~~~text
{'local': 28, 'total': 51, 'checks': {'oci': 'PASA_LOCAL', 'capas': 'PASA_LOCAL', 'plataforma': 'PASA_LOCAL', 'ns_propio': 'PASA_LOCAL', 'uid': 'PASA_LOCAL', 'cgroup_modelo': 'PASA_LOCAL', 'runtime_modelo': 'PASA_LOCAL', 'vm_modelo': 'PASA_LOCAL', 'red_modelo': 'PASA_LOCAL', 'puertos': 'PASA_LOCAL', 'volumen': 'PASA_LOCAL', 'secretos': 'PASA_LOCAL', 'health': 'PASA_LOCAL', 'contexto': 'PASA_LOCAL', 'dockerfile': 'PASA_LOCAL', 'cache': 'PASA_LOCAL', 'compose': 'PASA_LOCAL', 'sbom': 'PASA_LOCAL', 'vex': 'PASA_LOCAL', 'firma': 'PASA_LOCAL', 'procedencia': 'PASA_LOCAL', 'workflow': 'PASA_LOCAL', 'git': 'PASA_LOCAL', 'rollout': 'PASA_LOCAL', 'backup': 'PASA_LOCAL', 'telemetria': 'PASA_LOCAL', 'egreso': 'PASA_LOCAL', 'sonda_nativa': 'PASA_LOCAL', 'engine': 'NO_EJECUTADO', 'daemon_rootless': 'NO_EJECUTADO', 'runtime_oci': 'NO_EJECUTADO', 'seccomp_kernel': 'NO_EJECUTADO', 'cgroups_runtime': 'NO_EJECUTADO', 'aislamiento': 'NO_EJECUTADO', 'namespaces_nuevos': 'NO_EJECUTADO', 'red_real': 'NO_EJECUTADO', 'publish_real': 'NO_EJECUTADO', 'firewall_real': 'NO_EJECUTADO', 'volumes_runtime': 'NO_EJECUTADO', 'compose_cli': 'NO_EJECUTADO', 'buildkit': 'NO_EJECUTADO', 'secreto_runtime': 'NO_EJECUTADO', 'registry': 'NO_EJECUTADO', 'pull_platform': 'NO_EJECUTADO', 'sbom_scanner': 'NO_EJECUTADO', 'trivy': 'NO_EJECUTADO', 'cosign': 'NO_EJECUTADO', 'sigstore': 'NO_EJECUTADO', 'ci_runner': 'NO_EJECUTADO', 'restore_db': 'NO_EJECUTADO', 'canary_real': 'NO_EJECUTADO'}, 'gate': 'PENDIENTE'}
~~~

## Regresión completa

~~~bash
python3 -B -m unittest discover -s tests -v
~~~

160 métodos, sin saltos.
