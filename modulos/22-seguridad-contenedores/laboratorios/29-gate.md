# Laboratorio 29 — Gate

[Índice](../README.md) · Lecciones: [47](../47-gate.md) · [Código](../codigo/gate.py)

**Modalidad:** Integración y pendientes. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Combina 28 oráculos y marca 23 pendientes reales. Lee la función demo y la clase de prueba Gate en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/gate.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Gate -q
~~~

Salida real:

~~~text
{'local': 28, 'total': 51, 'checks': {'oci': 'PASA_LOCAL', 'capas': 'PASA_LOCAL', 'plataforma': 'PASA_LOCAL', 'ns_propio': 'PASA_LOCAL', 'uid': 'PASA_LOCAL', 'cgroup_modelo': 'PASA_LOCAL', 'runtime_modelo': 'PASA_LOCAL', 'vm_modelo': 'PASA_LOCAL', 'red_modelo': 'PASA_LOCAL', 'puertos': 'PASA_LOCAL', 'volumen': 'PASA_LOCAL', 'secretos': 'PASA_LOCAL', 'health': 'PASA_LOCAL', 'contexto': 'PASA_LOCAL', 'dockerfile': 'PASA_LOCAL', 'cache': 'PASA_LOCAL', 'compose': 'PASA_LOCAL', 'sbom': 'PASA_LOCAL', 'vex': 'PASA_LOCAL', 'firma': 'PASA_LOCAL', 'procedencia': 'PASA_LOCAL', 'workflow': 'PASA_LOCAL', 'git': 'PASA_LOCAL', 'rollout': 'PASA_LOCAL', 'backup': 'PASA_LOCAL', 'telemetria': 'PASA_LOCAL', 'egreso': 'PASA_LOCAL', 'sonda_nativa': 'PASA_LOCAL', 'engine': 'NO_EJECUTADO', 'daemon_rootless': 'NO_EJECUTADO', 'runtime_oci': 'NO_EJECUTADO', 'seccomp_kernel': 'NO_EJECUTADO', 'cgroups_runtime': 'NO_EJECUTADO', 'aislamiento': 'NO_EJECUTADO', 'namespaces_nuevos': 'NO_EJECUTADO', 'red_real': 'NO_EJECUTADO', 'publish_real': 'NO_EJECUTADO', 'firewall_real': 'NO_EJECUTADO', 'volumes_runtime': 'NO_EJECUTADO', 'compose_cli': 'NO_EJECUTADO', 'buildkit': 'NO_EJECUTADO', 'secreto_runtime': 'NO_EJECUTADO', 'registry': 'NO_EJECUTADO', 'pull_platform': 'NO_EJECUTADO', 'sbom_scanner': 'NO_EJECUTADO', 'trivy': 'NO_EJECUTADO', 'cosign': 'NO_EJECUTADO', 'sigstore': 'NO_EJECUTADO', 'ci_runner': 'NO_EJECUTADO', 'restore_db': 'NO_EJECUTADO', 'canary_real': 'NO_EJECUTADO'}, 'gate': 'PENDIENTE'}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.111s

OK
~~~

## Control negativo y variación

Verifica NO_EJECUTADO en runtime_oci y PENDIENTE aunque no haya FALLA local. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
